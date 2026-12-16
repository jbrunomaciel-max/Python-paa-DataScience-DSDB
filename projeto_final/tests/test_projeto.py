"""Testes da base, dos indicadores, dos gráficos, do modelo e do dashboard."""
from io import BytesIO
from pathlib import Path
import sys
import unittest

import pandas as pd
from streamlit.testing.v1 import AppTest

PASTA = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PASTA))

from atividade_01_dados import ARQUIVO_PADRAO, carregar_dados
from atividade_02_indicadores import calcular_indicadores, producao_por_turno
from atividade_03_graficos import (
    grafico_status, grafico_producao_turno, grafico_turno_status,
    grafico_dispersao_status, grafico_dispersao_cluster, grafico_cluster_status,
)
from atividade_04_kmeans import aplicar_kmeans, perfil_clusters
from atividade_05_analise import comparar_k


class TestProjeto(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = carregar_dados()

    def test_base_e_upload(self):
        self.assertEqual(self.df.shape, (100, 7))
        self.assertEqual(int(self.df.isnull().sum().sum()), 0)
        upload = BytesIO(ARQUIVO_PADRAO.read_bytes())
        pd.testing.assert_frame_equal(carregar_dados(upload), self.df)
        with self.assertRaises(ValueError):
            carregar_dados(BytesIO(b"coluna_invalida\n1\n"))
        duplicadas = pd.concat([self.df, self.df.iloc[:1]])
        with self.assertRaises(ValueError):
            carregar_dados(BytesIO(duplicadas.to_csv(index=False).encode("utf-8")))

    def test_indicadores(self):
        kpis = calcular_indicadores(self.df)
        self.assertEqual(kpis["total_maquinas"], 100)
        self.assertEqual(kpis["maquinas_defeituosas"], 25)
        self.assertEqual(kpis["percentual_defeituosas"], 25)
        self.assertAlmostEqual(kpis["temperatura_media"], 56.0157)
        self.assertAlmostEqual(kpis["corrente_media"], 13.4843)
        self.assertAlmostEqual(kpis["vibracao_media"], 3.1427)
        self.assertEqual(int(producao_por_turno(self.df)["producao_unidades"].sum()), 65904)

    def test_clusters_e_status_fora_do_treino(self):
        referencia, _, _ = aplicar_kmeans(self.df, 3)
        trocado = self.df.copy()
        trocado["status"] = trocado["status"].map({
            "Não defeituosa": "Defeituosa", "Defeituosa": "Não defeituosa"
        })
        dados, _, _ = aplicar_kmeans(trocado, 3)
        pd.testing.assert_series_equal(referencia["cluster"], dados["cluster"])
        for k in range(2, 7):
            agrupado, inercia, silhouette = aplicar_kmeans(self.df, k)
            perfil = perfil_clusters(agrupado)
            self.assertEqual(len(perfil), k)
            self.assertEqual(perfil["total"].sum(), 100)
            self.assertEqual(perfil["defeituosas"].sum(), 25)
            self.assertGreater(inercia, 0)
            self.assertTrue(-1 <= silhouette <= 1)
        perfil = perfil_clusters(referencia).set_index("cluster")
        self.assertEqual(int(perfil.loc[1, "defeituosas"]), 24)
        self.assertEqual(int(perfil.loc[1, "total"]), 24)
        with self.assertRaises(ValueError):
            aplicar_kmeans(self.df, 7)

    def test_graficos(self):
        dados, _, _ = aplicar_kmeans(self.df, 3)
        fig = grafico_status(self.df)
        self.assertEqual(sum(fig.data[0].values), 100)
        fig = grafico_producao_turno(self.df)
        self.assertEqual(sum(sum(t.y) for t in fig.data), 65904)
        fig = grafico_turno_status(self.df)
        self.assertEqual(sum(sum(t.y) for t in fig.data), 100)
        self.assertEqual(fig.layout.barmode, "group")
        fig = grafico_dispersao_status(self.df)
        self.assertEqual(sum(len(t.x) for t in fig.data), 100)
        fig = grafico_dispersao_cluster(dados)
        self.assertEqual(len(fig.data), 3)
        self.assertEqual(sum(len(t.x) for t in fig.data), 100)
        fig = grafico_cluster_status(dados)
        self.assertEqual(sum(sum(t.y) for t in fig.data), 100)
        self.assertEqual(fig.layout.barmode, "group")

    def test_comparacao(self):
        comparacao = comparar_k(self.df)
        self.assertListEqual(comparacao["K"].tolist(), [2, 3, 4])
        self.assertEqual(int(comparacao.loc[comparacao["Silhouette"].idxmax(), "K"]), 3)

    def test_interface_e_k_dinamico(self):
        at = AppTest.from_file(str(PASTA / "app.py"), default_timeout=60).run()
        self.assertFalse(at.exception)
        self.assertEqual(len(at.get("plotly_chart")), 6)
        self.assertEqual(len(at.metric), 9)
        self.assertEqual(at.metric[0].value, "100")
        self.assertEqual(at.metric[1].value, "25")
        self.assertEqual(at.metric[2].value, "25,00%")
        for k in range(2, 7):
            at.slider[0].set_value(k).run()
            self.assertFalse(at.exception)
            self.assertEqual(at.metric[6].value, str(k))
            self.assertEqual(len(at.get("plotly_chart")), 6)


if __name__ == "__main__":
    unittest.main()

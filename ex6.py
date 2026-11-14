# Amarzena o preco na variavel 'preco'  e substitui virgula por ponto para a conversao correta para float
preco = float(input("Digite o preco: ").replace(",","."))
print(f"Preco: R$ {preco:.2f}")

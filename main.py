def Decorator(Decorator_function):
	def function(v1,v0,t):
		v1_int = int(v1)
		v0_int = int(v0)
		t_int = int(t)
		print('Ускорение и расстояние')
		Decorator_function(v1,v0,t)
		print(f'Расстояние - {((v0_int+v1_int)/2)*t_int}')
	return function

@Decorator
def a(v1,v0,t):
	print(f'Ускорение - {(int(v1)-int(v0))/int(t)}')

v1 = input('Введите конечную скорость: ')
v0 = input('Введите начальную скорость: ')
t = input('Введите время: ')
a(v1,v0,t)

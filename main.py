print('Hello from repository!')

def print_author():
	author = os.getenv('AUTHOR')
	print(f"Автор проекта: {author}")

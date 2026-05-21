def swap_values(a, b):
	return b, a


def main():
	# Read two values separated by space and print them swapped.
	a, b = input().split()
	a, b = swap_values(a, b)
	print(a, b)


if __name__ == "__main__":
	main()



def main():
	nums = []
	print("Enter 5 numbers (integers or floats):")
	while len(nums) < 5:
		try:
			s = input(f"Number {len(nums)+1}: ")
			val = float(s) if ('.' in s) else int(s)
			nums.append(val)
		except ValueError:
			print("Invalid input, please enter a numeric value.")

	print("Numbers entered:", nums)
	largest = max(nums)
	print("Largest number:", largest)

if __name__ == '__main__':
	main()

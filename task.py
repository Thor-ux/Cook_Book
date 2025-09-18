def read_cook_book(filename):
    cook_book = {}

    with open(filename, encoding='utf-8') as file:
        while True:
            dish_name = file.readline().strip()
            if not dish_name:
                break
            try:
                ingredient_count = int(file.readline())
            except ValueError:
                print(f"⚠️  Invalid ingredient count for dish: {dish_name}")
                continue

            ingredients = []

            for _ in range(ingredient_count):
                line = file.readline().strip()
                parts = [item.strip() for item in line.split('|')]
                if len(parts) != 3:
                    print(f"⚠️  Skipping malformed line in {dish_name}: {line}")
                    continue

                name, quantity, measure = parts
                ingredients.append({
                    'ingredient_name': name,
                    'quantity': int(quantity),
                    'measure': measure
                })

            cook_book[dish_name] = ingredients
            file.readline()

    return cook_book

def get_shop_list_by_dishes(dishes, person_count, cook_book):
    shop_list = {}

    for dish in dishes:
        if dish not in cook_book:
            print(f"⚠️  Dish '{dish}' not found in cook_book. Skipping.")
            continue
        for ingredient in cook_book[dish]:
            name = ingredient['ingredient_name']
            quantity = ingredient['quantity'] * person_count
            measure = ingredient['measure']

            if name in shop_list:
                shop_list[name]['quantity'] += quantity
            else:
                shop_list[name] = {
                    'measure': measure,
                    'quantity': quantity
                }

    return shop_list

def merge_files_by_line_count(file_list, output_file):
    file_data = []

    for filename in file_list:
        with open(filename, encoding='utf-8') as f:
            lines = f.readlines()
            file_data.append((filename, len(lines), lines))

    file_data.sort(key=lambda x: x[1])

    with open(output_file, 'w', encoding='utf-8') as out_file:
        for name, line_count, content in file_data:
            out_file.write(f"{name}\n{line_count}\n")
            out_file.writelines(content)
            out_file.write("\n")

def main():
    print("📖 Reading cook_book from file...")
    cook_book = read_cook_book('recipes.txt')

    print("\n📘 cook_book:")
    for dish, ingredients in cook_book.items():
        print(f"{dish}:")
        for item in ingredients:
            print(f"  {item}")

    print("\n🛒 Generating shopping list for: ['Запеченный картофель', 'Омлет'], 2 persons")
    shopping_list = get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2, cook_book)

    print("\n🧾 Shopping List:")
    for ingredient, data in shopping_list.items():
        print(f"{ingredient}: {data}")

    print("\n📂 Merging text files into 'merged_result.txt'...")
    file_list = ['1.txt', '2.txt', '3.txt']
    merge_files_by_line_count(file_list, 'merged_result.txt')

    print("✅ File 'merged_result.txt' created successfully!")

if __name__ == '__main__':
    main()
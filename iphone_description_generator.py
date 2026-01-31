#!/usr/bin/env python3
"""
iPhone Sales Description Generator
This script asks questions about an iPhone for sale and generates a realistic sales description.
"""

def get_user_input():
    """Collect information about the iPhone from the seller."""
    print("Добро пожаловать в генератор описания для продажи iPhone!")
    print("Ответьте на несколько вопросов, чтобы создать привлекательное описание.")
    print()

    # Basic information
    model = input("Введите модель iPhone (например, iPhone 13, iPhone SE 2022): ").strip()
    
    storage = input("Введите объем памяти (например, 128 ГБ, 256 ГБ): ").strip()
    
    color = input("Введите цвет устройства: ").strip()
    
    year = input("Введите год приобретения или производства: ").strip()
    
    # Condition
    condition = input("Опишите состояние устройства (например, хорошее, отличное, есть небольшие потертости): ").strip()
    
    # Functionality
    battery_health = input("Процент износа батареи (или просто оценка состояния батареи): ").strip()
    
    all_functions_working = input("Все ли функции работают исправно? (да/нет): ").strip().lower() == 'да'
    
    if not all_functions_working:
        issues = input("Какие функции не работают или имеют проблемы: ").strip()
    else:
        issues = None
    
    # Additional features
    has_original_accessories = input("Есть ли оригинальные аксессуары (наушники, чехол, зарядное устройство)? (да/нет): ").strip().lower() == 'да'
    
    # Price and negotiation
    price = input("Укажите цену: ").strip()
    
    price_negotiable = input("Возможен ли торг? (да/нет): ").strip().lower() == 'да'
    
    # Location and contact
    location = input("Где находится устройство для осмотра/передачи? ").strip()
    
    contact_info = input("Как с вами связаться (телефон, Telegram, WhatsApp и т.д.)? ").strip()
    
    return {
        'model': model,
        'storage': storage,
        'color': color,
        'year': year,
        'condition': condition,
        'battery_health': battery_health,
        'all_functions_working': all_functions_working,
        'issues': issues,
        'has_original_accessories': has_original_accessories,
        'price': price,
        'price_negotiable': price_negotiable,
        'location': location,
        'contact_info': contact_info
    }

def generate_description(data):
    """Generate a realistic sales description based on collected data."""
    description = []
    
    # Opening
    description.append(f"Продается {data['model']} {data['storage']}, {data['color']} цвет.\n")
    
    # Year and condition
    description.append(f"Приобретен в {data['year']} году. Состояние - {data['condition']}.\n")
    
    # Battery info
    description.append(f"Состояние батареи: {data['battery_health']}.\n")
    
    # Functionality
    if data['all_functions_working']:
        description.append("Все функции работают исправно.\n")
    else:
        description.append(f"Не работают/имеются проблемы: {data['issues']}.\n")
    
    # Accessories
    if data['has_original_accessories']:
        description.append("Имеются оригинальные аксессуары (зарядное устройство, наушники, возможно чехол).\n")
    else:
        description.append("Аксессуары не сохранились, продается без комплекта.\n")
    
    # Price and negotiation
    price_text = f"{data['price']}"
    if data['price_negotiable']:
        price_text += " (торг уместен)"
    else:
        price_text += " (фикс)"
    
    description.append(f"\nЦена: {price_text}.\n")
    
    # Location and contact
    description.append(f"Расположение: {data['location']}.\n")
    description.append(f"Связаться: {data['contact_info']}.\n")
    
    # Closing
    description.append("\nВозможен осмотр перед покупкой. Работаю честно!\n")
    
    return "".join(description)

def main():
    """Main function to run the generator."""
    try:
        # Get information from user
        iphone_data = get_user_input()
        
        # Generate description
        description = generate_description(iphone_data)
        
        # Print the generated description
        print("\n" + "="*50)
        print("Ваше описание для продажи iPhone:")
        print("="*50)
        print(description)
        
        # Save to file
        filename = f"iphone_sale_description_{iphone_data['model'].replace(' ', '_')}.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(description)
        
        print(f"\nОписание сохранено в файл: {filename}")
        
    except KeyboardInterrupt:
        print("\n\nПроцесс прерван пользователем.")
    except Exception as e:
        print(f"Произошла ошибка: {e}")

if __name__ == "__main__":
    main()
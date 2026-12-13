# task 1:
person = ['John', 'Doe', 'New York', '+1372829383739', 'US']
name, last_name, city, phone, country = person
print(name, last_name, city, phone, country)

# task 2:
result_1 = 'результат операции: 42'
print(result_1.index(':'))
number_1 = result_1[result_1.index(':') + 2:]
int_number_1 = int(number_1)
sum_1 = int_number_1 + 10
print(sum_1)


result_2 = 'результат операции: 514'
print(result_2.index(':'))
number_2 = result_2[result_2.index(':') + 2:]
int_number_2 = int(number_2)
sum_2 = int_number_2 + 10
print(sum_2)


result_3 = 'результат работы программы: 9'
print(result_3.index(':'))
number_3 = result_3[result_3.index(':') + 2:]
int_number_3 = int(number_3)
sum_3 = int_number_3 + 10
print(sum_3)

# task 3:
students = ['Ivanov', 'Petrov', 'Sidorov']
subjects = ['math', 'biology', 'geography']
students = ', '.join(students)
subjects = ', '.join(subjects)
my_text = f'Students {students} study these subjects: {subjects}'
print(my_text)

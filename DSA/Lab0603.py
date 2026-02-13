class Student():
    def __init__(self, std_id, name, gpa):
        self.std_id = std_id
        self.name = name
        self.gpa = gpa
    def print_details(self):
        print("ID:",self.std_id)
        print("Name:",self.name)
        print("GPA:",f"{self.gpa:.2f}")
    def binary_search(self, data, name):
        begin = 0
        end = len(data) - 1
        time = 0
        while begin <= end:
            mid = (begin +end)//2
            time += 1
            if name > data[mid].name:
                begin = mid + 1
            elif name < data[mid].name:
                end = mid - 1
            else:
                break #ตรงนี้ตาม Slide ใช้ begin = end + 1 จะทำให้ begin > end แล้วจบ Loop
        if name == data[mid].name:
            print(f"Found {name} at index {mid}")
            data[mid].print_details()
        else:
            print(f"{name} does not exists.")
        print(f"Comparisons times: {time}")


def main(text_in):
    import json
    std_in = json.loads(text_in)
    students = []
    for item in std_in:
        std = Student(item["id"], item["name"], item["gpa"])
        students.append(std)
    std.binary_search(students, str(input()))

main(input())
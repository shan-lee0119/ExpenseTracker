from datetime import datetime
import csv


records=[]

def load_records():
    try:
        with open("records.csv","r", encoding="UTF-8") as file:
            reader=csv.DictReader(file)
            for row in reader:
                row["amount"]=float(row["amount"])
                records.append(row)
    except FileNotFoundError:
        pass


def add_record():
    print("\n---Add a new expense---")
    date=input("Date(YYYY-MM-DD):")
    description=input("Description")
    category=input("Category")
    amount_text=input("Amount")

    try:
        amount=float(amount_text)
    except ValueError:
        print("Amount must be a number")
        return

    record={
        "date": date,
        "description": description,
        "category":category,
        "amount":amount,

    }

    records.append(record)
    print("Expense added successfully")

    with open("records.csv","a",newline='',encoding="utf-8")as file:
        writer=csv.writer(file)
        writer.writerow([date,description,category,amount])



def list_records():
    print("\n---View all expenses---")
    if not records:
        print("No expense records")
        return

    for i,record in enumerate(records,start=1):
        print(
            f"{i}.{record['date']} | {record['description']}"
            f" | {record['category']} | ${record['amount']}"
        )

def total():
    total=0
    for record in records:
        total+=record["amount"]
    print(total)

def category_total():
    if not records:
        print("No expense records")
        return
    category_totals={}
    for record in records:
        category=record["category"]
        amount=record["amount"]

        if category not in category_totals:
            category_totals[category]=0
        
        category_totals[category]+=amount

    print("\n---Total amount by category---")
    for category, total_amount in category_totals.items():
        print(f"{category}:{total_amount}")

def delete_record():
    print("\n---Delete an expense---")
    
    if not records:
        print("No expense records")
        return
    for i,record in enumerate(records, start=1):
        print(f'{i}.{record["date"]}|{record["description"]}|'
        f'{record["category"]}|{record["amount"]}')

    index_text=input("Enter the number of the expense to delete:")
    
    try:
        index=int(index_text)
    except ValueError:
        print("The number must be a valid integer")
        return
    
    if 1<=index<=len(records):
        target=records[index-1]
        answer=input(
            f"\nAre you sure you want to delete this expense?Y or N--"
            f"{index}.{target['date']}|{target['description']}|{target['category']}|${target['amount']}")
        if answer=="Y":
            deleted=records.pop(index-1)
            print("Expense deleted successfully")
            print(f'{deleted["date"]} | {deleted["description"]} | {deleted["category"]} | {deleted["amount"]}')
        else:
            return
    else:
        print("No records found")
        return
    
    with open('records.csv',"w",newline="",encoding="utf-8") as file:
        writer=csv.writer(file)
        writer.writerow(["date","description","category","amount"])

        for record in records:
            writer.writerow([
                record["date"],
                record["description"],
                record["category"],
                record["amount"]
            ])


def modify_record():

    if not records:
        print("No expense records")
        return
    for i, record in enumerate(records,start=1):
        print(f"{i}.{record['date']}|{record['description']}|{record['category']}|{record['amount']}")


    while True:
        modify_number=input("\nEnter the number of the expense to edit:")
    
        try:
            index=int(modify_number)
        except ValueError:
            print("Invalid input")
            return

        if not 1<=index<=len(records):
            print("Invalid input")
            return
    
        target=records[index-1]

        new_date=input(f"Current date{target['date']}-press Enter to keep it,or enter a new date:")
        if new_date.strip() !="":
            target["date"]=new_date

        new_description=input(f"Current description{target['description']}-press Enter to keep it,or enter a new description:")
        if new_description.strip() !="":
            target["description"]=new_description

        new_category=input(f"Current category:{target['category']}-press Enter to keep it,or enter a new category:")
        if new_category.strip()!="":
            target["category"]=new_category

        new_amount_text=input(f"Current amount:{target['amount']}-press Enter to keep it,or enter a new amount:")
        if new_amount_text.strip()!="":
            try:
                new_amount=float(new_amount_text)
                target["amount"]=new_amount
            except ValueError:
                print("Invalid input, amount must be a number")

        check_again=input("\nDo you want to edit another record? Y or N")
        answer=check_again.strip().upper()

        if answer =="Y":
            continue
        else:
            break 

    with open("records.csv","w",newline="",encoding="utf-8")as file:
        writer=csv.writer(file)
        writer.writerow(["date","description","category","amount"])

        for record in records:
            writer.writerow([record["date"],record["description"],record["category"],record["amount"]])
    
def search_by_category():
    
    if not records:
        print("No expense records")
        return
    
    keyword=input("Enter the category to search:")
    keyword=keyword.strip().lower()

    found=False
    subtotal=0

    for i,record in enumerate(records,start=1):
        category=record["category"].strip().lower()

        if category==keyword:
            found=True
            print(f"{i}.{record['date']}|{record['description']}|{record['category']}|{record['amount']}")
            subtotal+=record['amount']

    if not found:
        print("No records found")
    else:
        print(f"\n {keyword} total:{subtotal}")

def search_by_date_range():
    start_date=input("Enter the start date(YYYY-MM-DD):").strip()
    try:
        start_date=datetime.strptime(start_date,"%Y-%m-%d")
    except ValueError:
        print(f"Invalid format. Please use YYYY-MM-DD")
        return

    end_date=input("Enter the end date(YYYY-MM-DD):").strip()
    try:
        end_date=datetime.strptime(end_date,"%Y-%m-%d")
    except ValueError:
        print(f"Invalid format. Please use YYYY-MM-DD")
        return
    
    found=False
    subtotal=0

    for record in records:

        record_date=datetime.strptime(record["date"],"%Y-%m-%d")

        if start_date<=record_date<=end_date:
            print(f"{record['date']}|{record['description']}|{record['category']}|{record['amount']}")
            found=True
            subtotal+=record["amount"]
    
    if not found:
        print("\nNo records found")
    else:
        print(f"\nTotal:{subtotal}")

def search_by_month():
    
    if not records:
        print("No expense records")
        return
    search_year=input("Enter the year to search:").strip()
    
    try:
        year=int(search_year)
    except ValueError:
        print("Invalid year")
        return

    if len(search_year)!=4:
        print("Invalid year")
        return
    
    search_month=input("Enter the month to search:").strip()

    try:
        month=int(search_month)
    except ValueError:
        print("Invalid month")
        return
    
    if not 1<=month<=12:
        print("Invalid month")
        return
    
    search_month=search_month.zfill(2)

    found=False
    subtotal=0

    year_month=f"{search_year}-{search_month}"

    for record in records:
        if record["date"][0:7]==year_month:
            print(f"{record['date']}|{record['description']}|{record['category']}|{record['amount']}")
            found=True
            subtotal+=record['amount']

    if not found:
        print("No expense records")
        return
    else:
        print(f"{year_month} total:{subtotal}")


def monthly_report():
    if not records:
        print("No records found")
        return
    search_year=input("Enter year:").strip()
    try:
        year=int(search_year)
    except ValueError:
        print("Invalid year")
        return
    if len(search_year)!=4:
        print("Invalid year")
        return

    search_month=input("Enter month:").strip()
    try:
        month=int(search_month)
    except ValueError:
        print("Invalid month")
        return
    
    if not 1<=month<=12:
        print("Invalid month")
        return
    
    search_month=search_month.zfill(2)
    year_month=f"{search_year}-{search_month}"

    count=0
    total=0
    max_amount=None
    max_record=None

    for record in records:
        if record["date"][0:7]==year_month:
            count+=1
            total+=record["amount"]

            if max_record is None:
                max_amount=record["amount"]
                max_record=record

            elif record["amount"]> max_amount:
                max_amount=record["amount"]
                max_record=record

    if count==0:
        print('No expense record')
        return
    
    
    avg=round(total/count,2)

    print(
        f"\n{year_month}report\nNumber of records:{count}\nTotal expense:{total}\nAverage expense per record:{avg}\nHighest expense:{max_amount}(Date:{max_record['date']}、Description:{max_record['description']}、Category:{max_record['category']})"
    )

def main():
    load_records()

    while True:
        print("\n=====Expense tracker=====")
        print('1.Add a new expense')
        print('2.View all expenses')
        print('3.Exit')
        print('4.Total amount')
        print('5.Total amount by category')
        print('6.Delete an expense')
        print('7.Edit an expense')
        print('8.View expenses by category')
        print('9.Search expense by date range')
        print('10.Search expenses for a specific month')
        print('11.View monthly expense report')
        choice=input("\nPlease select an option(1-11):")

        if choice=="1":
            add_record()
        elif choice=="2":
            list_records()
        elif choice=="3":
            print("Goodbye!")
            break
        elif choice=="4":
            total()
        elif choice=="5":
            category_total()
        elif choice=="6":
            delete_record()
        elif choice=="7":
            modify_record()
        elif choice=="8":
            search_by_category()
        elif choice=="9":
            search_by_date_range()
        elif choice=="10":
            search_by_month()
        elif choice=="11":
            monthly_report()
        else:
            print("Invalid input")

if __name__=="__main__":
    main()

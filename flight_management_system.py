import mysql.connector as co
from tabulate import tabulate
import pickle
import os

mycon = co.connect(host="localhost", user="root", password="prouser")
cursor = mycon.cursor(buffered=True)
cursor.execute("create database if not exists FLIGHT_BOOKING;")
cursor.execute("use FLIGHT_BOOKING;")
cursor.execute("CREATE TABLE if not exists FLIGHT_MASTER(fid int,gate_no varchar(20),flight_name varchar(20),source varchar(100),destination varchar(100),b_class int,b_seats varchar(20),e_class int,e_seats varchar(20));")
cursor.execute("CREATE TABLE if not exists RESERVATION(rid int , fid int, flight_name varchar(20),source varchar(20),destination varchar(20),seats_resv int , date_resv DATE ,total_bill varchar(20));")
cursor.execute("CREATE TABLE if not exists CANCELLATION (rid int,fid int ,flight_name varchar(20),source varchar(20),destination varchar(20),seats_resv int , date_resv DATE ,refund varchar(20));")
mycon.commit()

"""*************
FUNCTION TO GENERATE FLIGHT ID
*************"""
 
def gen_fid():
    file_path = "flight.txt"

    try:
        # Check if the file exists
        if not os.path.exists(file_path):
            # Create the file if it doesn't exist
            with open(file_path, "w") as f:
                n = 1
                f.write(str(n))
        else:
            # Read and update the existing value
            with open(file_path, "r+") as f:
                n_str = f.read().strip()
                if not n_str:
                    n = 1
                else:
                    n = int(n_str)
                    n += 1
                    f.seek(0)
                    f.write(str(n))
                    f.truncate()

        return n

    except IOError as e:
        print(f'I/O error occurred: {e}')
        return None
  
"""***********

Function to Add FLIGHT

***********"""
def add_flight():
    try:
        while True:
            fid = gen_fid()
            gate_no = int(input("Enter gate number: "))
            flight_name = input("Enter name of the FLIGHT: ")
            source = input('Enter your source: ')
            destination = input("Enter your destination: ")
            b_class = int(input("Enter business class fare: "))
            b_seats = int(input('Enter no. of seats: '))
            e_class = int(input("Enter economy class fare: "))
            e_seats = int(input('Enter no. of seats: '))
            query ="INSERT INTO FLIGHT_MASTER VALUES ({},'{}','{}','{}','{}',{},'{}',{},'{}')".format(fid,gate_no,flight_name,source,destination,b_class, b_seats,e_class,e_seats)
            cursor.execute(query)
            mycon.commit()
            print("\n Flight added successfully")
            print("\n\n YOUR FLIGHT ID IS:", fid)
            print('Record has been saved in FLIGHT_MASTER table')
            ch=input("Want to Enter More records (Y/N): ")
            if ch in 'nN':
                break
    except Exception as e:
        print(f'Error in add_flight: {e}')

"""*****************
FUNCTION TO DISPLAY ALL FLIGHTS
*****************"""

def show_all_flight():
    try:
        
        strQry="select * from flight_master"
        cursor.execute(strQry)
        data = cursor.fetchall()
        if data == []:
            print("No records found")
        else:
            print("")
            h=["FLGHT ID","GATE NO","FLIGHT  NAME","SOURCE","DESTINATION","BCLASS","BSEATS","ECLASS","ESEATS"]
            #print(tabulate(data,headers=h,tablefmt='fancy_grid'))
            #print(tabulate(data,headers=h,tablefmt='textile'))
            print(tabulate(data,headers=h))
            
    except:
        print('error')
        

"""****************
FUNCTION TO SEARCH FLIGHT
****************"""
 
def search_flight():
    flag=0
    try:
        ano=int(input("Enter Flight ID : "))
        
        strQry="select * from FLIGHT_MASTER where fid="+str(ano)+""
        cursor.execute(strQry)
        data = cursor.fetchone()
        if data == []:
            print("Flight ID does not exist")
        else:
            print("Flight ID :",data[0])
            print("Gate no. :",data[1])
            print("Flight name:",data[2])
            print("Source :",data[3])
            print("Destination:",data[4])
            print("BClass Fare :",data[5])
            print("BClass seats:",data[6])
            print("EClass Fare:",data[7])
            print("EClass seats :",data[8])

        
    except :
        print('error ')
 
 
"""***************
FUNCTION TO MODIFY RECORD
***************"""
 
def modify_flight():
    print("1:Edit Gatenumber ")
    print("2:Edit Flight name")
    print("3:Edit Source")
    print("4:Edit Destination")
    print("5:Edit BClass Fare")
    print("6:Edit BClass seats")
    print("7:Edit EClass Fare")
    print("8:Edit EClass Seats")
    print("9:Return")
    print("\t\t-------------------------------------------------")
    
    choice=int(input("enter your choice"))
    
    if choice==1:
       edit_gateno()
    elif choice==2:
       edit_Fname()
    elif choice==3:
        edit_Psource()
    elif choice==4:
        edit_desti()
    elif choice==5:
        edit_Bclass()
    elif choice==6:
        edit_Bseats()
    elif choice==7:
        edit_Eclass()
    elif choice==8:
        edit_Eseats()
    elif choice==9:
           return
    else:
        print("Error:invalid choice try again.....")
        conti="press any key to return to main menu"

def edit_gateno():
    try:
        
        flightid=int(input('Enter flight id'))
        q="select * from flight_master where fid="+str(flightid)+""
        cursor.execute(q)
        data = cursor.fetchall()
        if data==[]:
            print("No record found")
        else:
            h=["FLIGHT ID","GATE NO.","FLIGHT NAME","SOURCE","DESTINSTION","BCLASS FARE","BCLASS SEATS","ECLASS FARE","ECLASS SEATS"]
            print(tabulate(data,headers=h))
            nm=input("enter new gate no.")
            st="update flight_master set gate_no='%s' where fid='%s'"%(nm,flightid)
            cursor.execute(st)
            mycon.commit()
            
            print('data updated successfully')
    except :
        print('error ')

def edit_Fname():
    try:
        
        flightid=int(input('Enter flight id: '))
        q="select * from flight_master where fid="+str(flightid)+""
        cursor.execute(q)
        data = cursor.fetchall()
        if data==[]:
            print("No record found")
        else:
            h=["FLIGHT ID","GATE NO.","FLIGHT NAME","SOURCE","DESTINSTION","BCLASS FARE","BCLASS SEATS","ECLASS FARE","ECLASS SEATS"]
            print(tabulate(data,headers=h))
            nm=input("enter new flight name: ")
            st="update flight_master set flight_name='%s' where fid='%s'"%(nm,flightid)
            cursor.execute(st)
            mycon.commit()
            
            print('data updated successfully')
    except :
        print('error ')

def edit_Psource():
    try:
        
        flightid=int(input('Enter flight id'))
        q="select * from flight_master where fid="+str(flightid)+""
        cursor.execute(q)
        data = cursor.fetchall()
        if data==[]:
            print("No record found")
        else:
            h=["FLIGHT ID","GATE NO.","FLIGHT NAME","SOURCE","DESTINSTION","BCLASS FARE","BCLASS SEATS","ECLASS FARE","ECLASS SEATS"]
            print(tabulate(data,headers=h))
            nm=input("enter new source: ")
            st="update flight_master set source='%s' where fid='%s'"%(nm,flightid)
            cursor.execute(st)
            mycon.commit()
            
            print('data updated successfully')
    except :
        print('error ')

def edit_desti():
    try:
        
        flightid=int(input('Enter flight id'))
        q="select * from flight_master where fid="+str(flightid)+""
        cursor.execute(q)
        data = cursor.fetchall()
        if data==[]:
            print("No record found")
        else:
            h=["FLIGHT ID","GATE NO.","FLIGHT NAME","SOURCE","DESTINSTION","BCLASS FARE","BCLASS SEATS","ECLASS FARE","ECLASS SEATS"]
            print(tabulate(data,headers=h))
            nm=input("enter new destination: ")
            st="update flight_master set destination='%s' where fid='%s'"%(nm,flightid)
            cursor.execute(st)
            mycon.commit()
            
            print('data updated successfully')
    except :
        print('error ')

def edit_Bclass():
    try:
        
        flightid=int(input('Enter flight id'))
        q="select * from flight_master where fid="+str(flightid)+""
        cursor.execute(q)
        data = cursor.fetchall()
        if data==[]:
            print("No record found")
        else:
            h=["FLIGHT ID","GATE NO.","FLIGHT NAME","SOURCE","DESTINSTION","BCLASS FARE","BCLASS SEATS","ECLASS FARE","ECLASS SEATS"]
            print(tabulate(data,headers=h))
            nm=int(input("enter new business calss fare: "))
            st="update flight_master set b_class='%s' where fid='%s'"%(nm,flightid)
            cursor.execute(st)
            mycon.commit()
            
            print('data updated successfully')
    except :
        print('error ')

def edit_Bseats():
    try:
        
        flightid=int(input('Enter flight id'))
        q="select * from flight_master where fid="+str(flightid)+""
        cursor.execute(q)
        data = cursor.fetchall()
        if data==[]:
            print("No record found")
        else:
            h=["FLIGHT ID","GATE NO.","FLIGHT NAME","SOURCE","DESTINSTION","BCLASS FARE","BCLASS SEATS","ECLASS FARE","ECLASS SEATS"]
            print(tabulate(data,headers=h))
            nm=int(input("enter total new business class seats"))
            st="update flight_master set b_seats='%s' where fid='%s'"%(nm,flightid)
            cursor.execute(st)
            mycon.commit()
            
            print('data updated successfully')
    except :
        print('error ')

def edit_Eclass():
    try:
        
        flightid=int(input('Enter flight id'))
        q="select * from flight_master where fid="+str(flightid)+""
        cursor.execute(q)
        data = cursor.fetchall()
        if data==[]:
            print("No record found")
        else:
            h=["FLIGHT ID","GATE NO.","FLIGHT NAME","SOURCE","DESTINSTION","BCLASS FARE","BCLASS SEATS","ECLASS FARE","ECLASS SEATS"]
            print(tabulate(data,headers=h))
            nm=int(input("enter new economy class fare"))
            st="update flight_master set e_class='%s' where fid='%s'"%(nm,flightid)
            cursor.execute(st)
            mycon.commit()
            
            print('data updated successfully')
    except :
        print('error ')

def edit_Eseats():
    try:
        
        flightid=int(input('Enter flight id'))
        q="select * from flight_master where fid="+str(flightid)+""
        cursor.execute(q)
        data = cursor.fetchall()
        if data==[]:
            print("No record found")
        else:
            h=["FLIGHT ID","GATE NO.","FLIGHT NAME","SOURCE","DESTINSTION","BCLASS FARE","BCLASS SEATS","ECLASS FARE","ECLASS SEATS"]
            print(tabulate(data,headers=h))
            nm=int(input("enter total new economy class seats : "))
            st="update flight_master set e_seats='%s' where fid='%s'"%(nm,flightid)
            cursor.execute(st)
            mycon.commit()
            
            print('data updated successfully')
    except :
        print('error ')

"""*************
FUNCTION TO DELETE FLIGHT
*************"""
 
def delete_flight(n):
    try:
        
        q="select * from FLIGHT_MASTER where fid="+str(n)+""
        cursor.execute(q)
        data = cursor.fetchall()
        if data==[]:
            print("No record found")
        else:
            h=["FLIGHT ID","GATE NO.","FLIGHT NAME","SOURCE","DESTINSTION","BCLASS FARE","BCLASS SEATS","ECLASS FARE","ECLASS SEATS"]
            print(tabulate(data,headers=h))
            c=input("Are you sure want to delete the account (Y/N) : ")
            if c=='Y' or c=='y':
                st="delete from FLIGHT_MASTER where fid="+str(n)+""
                cursor.execute(st)
                mycon.commit()
                print('FLIGHT Deleted successfully')
            
            
    except :
        print('error')


"""**************************
                        INTRODUCTORY FUNCTION
***************************"""
 
def intro():
    print ("FLIGHT RESERVATION SYSTEM")
    print ("PRESENTED BY : ANKIT KUMAR AND NANDINI KUMARI")
    print ("SCHOOL : JUSCO SCHOOL SOUTH PARK")

#**********************
# FLIGHT MENU FUNCTION
#*""" 
def flight_menu():
    while True:
        print (60*"=")
        print ("FLIGHT MENU")
        print ("1. Add New Flight")
        print ("2. Modify Existing Flight")
        print ("3. Delete Flight")
        print ("4. View All Flight")
        print ("5. Search Flight")
        print ("6. Back")
        try:
            ch=int(input("Enter Your Choice(1~6): "))
            if ch==1:
                add_flight()
                
            elif ch==2:
                modify_flight()
         
            elif ch==3:
                n=int(input("Enter FLIGHT ID : "))
                delete_flight(n)
         
            elif ch==4:
                show_all_flight()
         
            elif ch==5:
                search_flight()
         
            elif ch==6:
                print("\n")
                print("_")
                print("*THANK YOU")
                print("_")
                break
                
            else:
                print("Input correct choice...(1-6)")
         
        except NameError:
            print ("Input correct choice...(1-6)")
#"""""""*************************
                        #THE MAIN FUNCTION OF PROGRAM
#*""""""
 
intro()





     
#***********************

"""*************
FUNCTION TO GENERATE reservation ID
*************"""
 
def gen_rid():
    file_path = "resv.txt"

    try:
        # Check if the file exists
        if not os.path.exists(file_path):
            # Create the file if it doesn't exist
            with open(file_path, "w") as f:
                n = 1
                f.write(str(n))
        else:
            # Read and update the existing value
            with open(file_path, "r+") as f:
                n_str = f.read().strip()
                if not n_str:
                    n = 1
                else:
                    n = int(n_str)
                    n += 1
                    f.seek(0)
                    f.write(str(n))
                    f.truncate()

        return n

    except FileNotFoundError:
        print(f"File not found: {file_path}")
        return None

    except IOError as e:
        print(f'I/O error occurred: {e}')
        return None


"""***********
Function to Add Reservation
***********"""

def add_resv():
    try:
        s = 0
        rid = gen_rid()
        fid = int(input("Enter flight ID: "))
        flight_name = input("Enter Flight Name: ")
        source = input('Enter source: ')
        destination = input('Enter destination: ')
        s_class = input("Business or Economic class seat: ")
        seats_resv = int(input('Enter no of seats to be reserved: '))
        d_resv = input('Enter date of reservation (YYYY-MM-DD): ')
        
        # Retrieve class fares from the FLIGHT_MASTER table
        cursor.execute("SELECT b_class, e_class FROM FLIGHT_MASTER WHERE fid={} AND flight_name='{}' AND source='{}' AND destination='{}'".format(fid, flight_name, source, destination))
        result = cursor.fetchone()
        
        if result is not None:
            b_class, e_class = result
            if s_class.lower() == "business":
                s = s + b_class
            elif s_class.lower() == "economic":
                s = s + e_class
            total_bill = seats_resv * s
            
            # Insert into RESERVATION table
            query = "INSERT INTO RESERVATION VALUES ({}, {}, '{}', '{}', '{}', {}, '{}', {})".format(rid, fid, flight_name, source, destination, seats_resv, d_resv, total_bill)
            cursor.execute(query)
            
            mycon.commit()
            
            print("\n Flight Reserved Successfully")
            print("\n YOUR Reservation ID IS:", rid)
            print('Record has been saved in reservation table')
        else:
            print("Flight not found. Please check your input.")
    
    except Exception as e:
        print('Error:', e)

        
"""*****************
FUNCTION TO DISPLAY RESERVATION
*****************"""

def show_resv():
    try:
        
        strQry="select * from reservation;"
        cursor.execute(strQry)
        data = cursor.fetchall()
        if data == []:
            print("No records found")
        else:
            print("")
            h=["RESRVATION ID","FLIGHT ID","FLIGHT NAME","SOURCE.","DESTINATION","SEATS RESV","DATE OF RESV", "TOATAL BILL"]
            print(tabulate(data,headers=h))
       
    except:
        print('error')
        
"""*************

FUNCTION TO CANCEL RESERVATION

**************"""

def cancel_resv():
    try:
        n = int(input("Enter Reservation ID: "))
        
        query_fetch = "SELECT * FROM RESERVATION WHERE rid=" + str(n)
        cursor.execute(query_fetch)
        data = cursor.fetchone()
        
        if data is None:
            print("Reservation ID does not exist")
            return
        
        h = ["RESERVATION ID", "FLIGHT ID", "FLIGHT NAME", "SOURCE", "DESTINATION", "SEATS RESV", "DATE OF RESV", "TOTAL BILL"]
        print(tabulate([data], headers=h))
        c = input("Are you sure you want to delete the account (Y/N): ")
        if c.lower() == 'y':
            refund_amount = 0.5 * float(data[7])  # Assuming total_bill is at index 7 in your data tuple
            
            # Insert the canceled reservation into the cancellation table
            insert_query = "INSERT INTO CANCELLATION VALUES({}, {}, '{}', '{}', '{}', {}, '{}', {})".format(data[0], data[1], data[2], data[3], data[4], data[5], data[6], refund_amount)
            cursor.execute(insert_query)
            
            # Delete the reservation from the RESERVATION table
            delete_query = "DELETE FROM RESERVATION WHERE rid=" + str(n)
            cursor.execute(delete_query)
            
            mycon.commit()
            print("Reservation cancelled successfully")
            print("Refundable amount:", refund_amount)
    except Exception as e:
        print(f'Error in cancel_resv: {e}')
        
 
"""*****************
FUNCTION TO DISPLAY  CANCELLATION
*****************"""

def show_cancel():
    try:

        strQry="select * from cancellation"
        cursor.execute(strQry)
        data = cursor.fetchall()
        if data == []:
            print("No records found")
        else:
            print("")
            h=["RESRVATION ID","FLIGHT ID","FLIGHT NAME","SOURCE.","DESTINATION","SEATS RESV","DATE OF RESV", "REFUND"]
            print(tabulate(data,headers=h))

        
    except:
        print('error')

while True:
    print(50*"=")
    print( "\tMAIN MENU:")
    print(50*"=")
    print( "1. Flight Master Menu")
    print( "2. Flight Reservation")
    print( "3. Show Reservation")
    print( "4. Cancel Reservation")
    print( "5. Show  Cancellation")
    print( "6. Exit")
    try:
        ch=int(input("Enter Your Choice(1~6): "))
        if ch==1:
            flight_menu()
            
        elif ch==2:
            add_resv()
            
        elif ch==3:
            show_resv()
            
        elif ch==4:
            cancel_resv()
            
        elif ch==5:
            show_cancel()
            
        elif ch==6:
            print("\n")
            print("_")
            print("*THANK YOU")
            print("_")
            break
        
        else:
            print( "Input correct choice...(1-6)")
    except NameError:
        print( "Input correct choice...(1-6)")
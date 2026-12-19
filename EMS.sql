Create database employeemanagement;
Use employeemanagement;

Create table Employee(emp_id VARCHAR(100), first_name VARCHAR (100), last_name VARCHAR(100), phone VARCHAR(20), emp_pwd VARCHAR(150), primary key(emp_id));

INSERT INTO Employee values('Alice','Johnson','123-456-7890','sgkt986','alice.johnson@example.com'), -- HR Manager
('Bob','Smith','987-654-3210','wssds322','bob.smith@example.com'),             -- Recruiter under Alice
('Charlie','Brown','222-333-4444','frer236','charlie.brown@example.com'), -- Finance Manager
('Diana','Miller','555-111-2222','rghu475','diana.miller@example.com'),      -- Accountant under Charlie
('Ethan','Williams','444-999-8888','ghjk754','ethan.williams@example.com'), -- Software Engineer
('Fiona','Taylor','111-222-3333', 'kgdj357','fiona.taylor@example.com'),      -- SysAdmin under Ethan
('George','Harris','666-777-8888', 'efbh788','george.harris@example.com'); -- Sales Executive

Create table Department(dept_id VARCHAR(100), dept_name VARCHAR(100), location VARCHAR(100),primary key(dept_id));
INSERT INTO Department values('Human Resources','New York', 1), ('Finance', 'Chicago', 2), ('IT', 'San Francisco', 3), ('Sales', 'Los Angeles', 4);

SHOW DATABASES


SHOW VARIABLES WHERE Variable_name = 'port';

Create table Roles(role_id VARCHAR(100), role_name VARCHAR (100), salary Decimal (10, 2),primary key(role_id));
INSERT INTO Ad values('HR Manager', 65000, 1), ('Recruiter', 45000, 1), ('Finance Manager', 70000, 2), ('Accountant', 50000, 2), ('Software Engineer', 80000, 3), ('System Admin', 60000, 3), ('Sales Executive', 55000, 4);

Select * from table_name;

Update table_name set column_name= new_value
where primary_key=value;

Delete from table_name where primary_key=value;

Drop database emploee_management;

drop table employee;


/*
    Title: db_willson_financial_db.sql
    Author: Mollee Beck, Brian Guadron, Jarred Jones, Leon Truong, Joshua Xiong
    Date: 12/04/2026
    Description: Willson Financial database initialization script.
*/

-- Create database
Create database if not EXISTS willson_financial_db;

-- drop database user if exists
DROP USER IF EXISTS 'willson_user'@'localhost';

-- create willson_user and grant them all privileges to the willson_financial_db database
CREATE USER 'willson_user'@'localhost' IDENTIFIED WITH caching_sha2_password BY 'financial123';

-- grant all privileges to the willson_financial_db database to user willson_user on localhost
GRANT ALL PRIVILEGES ON willson_financial_db.* TO 'willson_user'@'localhost';

-- Selecting database
Use willson_financial_db;

-- Dropping tables if they are present
Drop table if EXISTS transactions;
Drop table if EXISTS assets;
Drop table if EXISTS accounts;
Drop table if EXISTS clients;

-- Create clients table
create table clients (
    client_id int auto_increment primary key,
    first_name varchar(50) not null,
    last_name varchar(50) not null,
    email varchar(75),
    phone_number varchar(20),
    address varchar(150),
    dob DATE,
    ssn varchar(11) not null unique,
    date_created Date not null
);

-- Create assets table
create table assets (
    asset_id int auto_increment primary key,
    client_id int not null,
    asset_type varchar(50) not null,
    asset_value decimal(12, 2) not null,

    foreign key (client_id)
    references clients(client_id)

);

-- Create account table
create table accounts (
    account_id int auto_increment primary key,
    client_id int not null,
    account_number varchar(30) not null unique,
    account_type varchar(50) not null,
    date_created Date not null,

    foreign key (client_id)
    references clients(client_id)

);

-- Create transactions table
create table transactions (
    transaction_id int auto_increment primary key,
    account_id int not null,
    transaction_date date not null,
    transaction_type varchar(50) not null,
    transaction_amount decimal(12, 2) not null,

    foreign key (account_id)
    references accounts(account_id)
);

-- Inserting clients data
Insert into clients
(first_name, last_name, email, phone_number, address, dob, ssn, date_created)
values
('John', 'Lennon', 'jojdhdfhfh@gmail.com', '402-412-1001', '3606 S 84th St, Omaha', '1944-10-15', '123-456-789','2026-01-10'),
('Eugene', 'Crabs', 'EGKrabs@mail.com', '478-444-7654', '123 Oakwood Street', '1945-11-19', '457-56-3241','2026-02-11'),
('Bob', 'Burger', 'BobBurg@mail.com', '124-555-5855', '4637 Shirewood', '1946-01-20', '548-11-2028','2026-03-12'),
('Tony', 'Stark', 'starkindustries@mail.com', '223-452-7651', '789 Elm Creek', '1947-02-21', '555-99-3333','2026-04-13'),
('Dark', 'Vader', 'Darkside@mail.com', '578-639-884', '1234 Stormtrooper Ln', '1948-10-16', '469-85-4848','2026-05-14'),
('Scooby', 'Doo', 'D@mail.com', '478-895-886', '456 Elm Street', '1949-09-21', '478-22-5263','2026-06-15');

-- Inserting accounts data
Insert into accounts
(client_id, account_number, account_type, date_created)
values
(1, '9876543', 'checking', '2026-06-05'),
(1, '9876544', 'saving', '2026-07-10'),
(2, '9876545', 'checking', '2026-08-11'),
(3, '9876546', 'investment', '2026-09-12'),
(4, '9876547', 'saving', '2026-10-13'),
(5, '9876548', 'investment', '2026-11-14'),
(6, '9876549', 'checking', '2026-12-15');

-- Inserting assets data
Insert into assets
(client_id, asset_type, asset_value)
values
(1, 'stocks', 10000.00),
(1, 'bonds', 5000.00),
(2, 'real state', 5000.00),
(2, 'stocks', 800.00),
(3, 'mutual funds', 3500.00),
(4, 'bonds', 6000.00),
(5, 'real state', 2500.00),
(6, 'stocks', 3750.00),
(6, 'commodity', 4500.00);

-- Inserting transactions data
Insert into transactions
(account_id, transaction_date, transaction_type, transaction_amount)
values
(1, '2026-11-01', 'credit', 1000.00),
(1, '2026-11-03', 'credit', 250.00),
(1, '2026-11-05', 'credit', 1500.00),
(1, '2026-11-07', 'credit', 2000.00),
(1, '2026-11-09', 'credit', 300.00),
(1, '2026-11-11', 'credit', 1200.00),
(1, '2026-11-13', 'debit', 1800.00),
(1, '2026-11-15', 'debit', 900.00),
(1, '2026-11-17', 'debit', 150.00),
(1, '2026-11-19', 'credit', 1100.00),
(1, '2026-11-21', 'debit', 2500.00),
(1, '2026-11-23', 'debit', 750.00),
(2, '2026-11-05', 'debit', 500.00),
(2, '2026-11-07', 'credit', 1500.00),
(2, '2026-11-10', 'credit', 750.00),
(2, '2026-11-13', 'debit', 200.00),
(2, '2026-11-17', 'credit', 1200.00),
(2, '2026-11-21', 'debit', 400.00),
(3, '2026-11-10', 'credit', 200.00),
(3, '2026-11-12', 'credit', 500.00),
(3, '2026-11-18', 'debit', 150.00),
(4, '2026-11-12', 'debit', 800.00),
(4, '2026-11-14', 'credit', 2000.00),
(4, '2026-11-20', 'debit', 350.00),
(5, '2026-11-15', 'debit', 1200.00),
(5, '2026-11-22', 'credit', 2500.00),
(6, '2026-11-20', 'debit', 600.00),
(6, '2026-11-25', 'credit', 1800.00),
(7, '2026-11-18', 'credit', 3000.00),
(7, '2026-11-26', 'debit', 500.00);

















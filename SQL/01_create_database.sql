-- ==========================================
-- File: 01_create_database.sql
-- Project: Sales Analysis Dashboard
-- ==========================================

-- Drop database if it already exists
DROP DATABASE IF EXISTS sales_analysis;

-- Create new database
CREATE DATABASE sales_analysis;

-- Use the database
USE sales_analysis;

-- Verify current database
SELECT DATABASE() AS Current_Database;
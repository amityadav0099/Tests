Feature: CRUD operations for Products

  Scenario: Read a product
    Given the database is initialized with sample data
    When I read the product with id "1"
    Then I should get a product named "Laptop"

  Scenario: List all products
    Given the database is initialized with sample data
    When I fetch all products
    Then I should see at least "1" products

  Scenario: Search by name
    Given the database is initialized with sample data
    When I search products by name "Laptop"
    Then I should get a product named "Laptop"

  Scenario: Search by category
    Given the database is initialized with sample data
    When I search products by category "electronics"
    Then I should get at least one in category "electronics"

  Scenario: Search by availability
    Given the database is initialized with sample data
    When I search products by availability "true"
    Then I should get only available products

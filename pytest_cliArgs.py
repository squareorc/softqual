'''
moduleName - to only run tests in that module 
DirectoryName/ - to run tests found in the specified directory 
-k "expression" - matches tests that found that match in the evaluatable expression in the strijng. the strig values can include module, class, and function names
-m "expression" - matches tests found that have a "pytest mark" decorator that matches the specified expression
-v - verbose
-q - run quietly with minimal output
-s - dont capture the console output (show print statements on the console)
--ignore - ignore the specified path when discovering tests
--maxfail - stop after the max number of failures
'''

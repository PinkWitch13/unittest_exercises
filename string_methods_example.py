#to execute tests without pasing env arguments:
 
#    $ python -m unittest discover

# for more verbal output I can pas a -v flag in 
# command line while runing test script, and by 
# using name of module (watch out for spelling!):

#   $ python -m unitest -v test_module_name     (verbosity)

#to see all available options for command line:

#    $ python -m unittest -h         (help)


# 1) import unittest module:

import unittest

# 2) create a subclass TestStringMethods of 
#    TestCase class form unittest module:

class TestStringMethods(unittest.TestCase):

# 3) for this class create three functions.
#        
#        - first asserting that function lower()
#          when called is lowering case of letters 
#          in given string    
#            
    def test_lower(self):
        self.assertEqual('FOO'.lower(), 'foo')

#        - second explaining when given string
#          is lowerkase, when not:


    def test_islower(self):
        self.assertTrue('foo'.islower())
        self.assertFalse('foO'.islower())

#        - Third asserting that while TypeError 
#          is not raised, given output of 
#          split function is exactly a list of 
#          every word from the given string.
#          If TypeError was raised, by default
#          change step for split function on 2, 
#          and this way exclude whitespaces         

    def test_split(self):
        s = 'hakuna matata'
        self.assertEqual(s.split(), ['hakuna', 'matata'])
        with self.assertRaises(TypeError):
            s.split(2)

#if script is runed directly as apython module 
if __name__ == '__main__':
    unittest.main(verbosity=2)

""" - TestCase is a parent Class of all     unittest I can write.
   All tests should be added as a subclasses of a TestCase class 
   functions. Its a collection of information what and why 
   is expected as output when function is called.

unittest.main(module='__main__',defaultTest=None, 
    argv=None, testRunner=None, 
    testLoader=unittest.defaultTestLoader, 
    exit=True, verbosity=1, failfast=None, 
    catchbreak=None, buffer=None, warnings=None)

    - module - saying what tests should run, 
    when unittest subclass is uploded directly 
    as a module

    - defaultTest - saying precisly which tests
    should be executed

    - argv - telling how many arguments unittest 
    should expect to be passed from envirement

    - testRunner - a ("engine") framework, 
    allowing to execute tests from the command line 
    and give output to the user  

    -testRunner - 


           """
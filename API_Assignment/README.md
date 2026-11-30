# API Assignment

## Task 1: Dog Facts
- Utilized Dog API to pull a single dog fact or quit when requested. 

- My script first imports requests to be able to pull from the Dog API. Then, in the function get_dog_fact(), it enters a Try block in which it attempts to pull a response from the Dog API for a dog fact. There is an except block that error-catches in case the fact cannot be fetched.

- Then, for the main block, users are given a choice to press enter for a dog fact to be printed by calling get_dog_fact() or enter 'q' to quit. This is put into a while True loop so this can be done as many times as desired.

## Task 2: NationNode and Abstract's Holiday API
- In my hypothetical web application, I would utlize Abstract's Holiday API to generate a holiday on the date requested using the calendar on the page. Then, once the holiday info is pulled from that API, I would ise the NationNode API to pull specific information on the country the holiday orignated from, like population and ongitude/latitude as shown in the example wireframe.

- To implement this, I would have to import requests to be able to pull from both APIs, as well as format the pulled data to be placed correctly on the webpage. I could create something like this on Streamlit and would only have to import Streamlit to create the UI and host it on the web. 

<p align="center">
    <img src="image.png" alt="Project Screenshot" width="450">
</p>
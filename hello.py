import requests

response = requests.get("https://docs.github.com/rest/overview/resources-in-the-rest-api#rate-limiting")
print(response.status_code) # should print 200

#https://www.youtube.com/watch?v=ygXn5nV5qFc&list=PL-Y17yukoyy0SupAJSPQYg_Lvre9Kt9EG : 51.31
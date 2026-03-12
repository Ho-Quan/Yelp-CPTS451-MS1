import json


def cleanStr4SQL(s):
    return s.replace("'","''").replace("\n"," ")

def getAttributes(attributes):
    L = []
    for (attribute, value) in list(attributes.items()):
        if isinstance(value, dict):
            L += getAttributes(value)
        else:
            L.append((attribute,value))
    return L

def parseBusinessData():
    print("Parsing businesses...")
    #read the JSON file
    with open('./yelp_business.JSON','r') as f:
        outfile =  open('./yelp_business.txt', 'w')
        line = f.readline()
        count_line = 0
        #read each JSON abject and extract data
        while line:
            data = json.loads(line)
            business = data['business_id'] #business id
            business_str =  "'" + cleanStr4SQL(data['name']) + "'," + \
                            "'" + cleanStr4SQL(data['address']) + "'," + \
                            "'" + cleanStr4SQL(data['city']) + "'," +  \
                            "'" + data['state'] + "'," + \
                            "'" + data['postal_code'] + "'," +  \
                            str(data['latitude']) + "," +  \
                            str(data['longitude']) + "," + \
                            str(data['stars']) + "," + \
                            str(data['review_count']) + "," + \
                            str(data['is_open'])
            outfile.write(business_str + '\n')

            # process business categories
            for category in data['categories']:
                category_str = "'" + business + "','" + category + "'"
                outfile.write(category_str + '\n')

            # process business hours
            for (day,hours) in data['hours'].items():
                hours_str = "'" + business + "','" + str(day) + "','" + str(hours.split('-')[0]) + "','" + str(hours.split('-')[1]) + "'"
                outfile.write( hours_str +'\n')

            #process business attributes
            for (attr,value) in getAttributes(data['attributes']):
                attr_str = "'" + business + "','" + str(attr) + "','" + str(value)  + "'"
                outfile.write(attr_str +'\n')

            line = f.readline()
            count_line +=1
    print(count_line)
    outfile.close()
    f.close()


def parseReviewData():
    print("Parsing reviews...")
    with open('./yelp_review.JSON', 'r') as f:
        outfile = open('./yelp_review.txt', 'w')
        line = f.readline()
        count_line = 0
        while line:
            data = json.loads(line)

            review_str = (
                "'" + cleanStr4SQL(data['review_id'])   + "'," +
                "'" + cleanStr4SQL(data['user_id'])     + "'," +
                "'" + cleanStr4SQL(data['business_id']) + "'," +
                str(data['stars'])                      + ","  +
                "'" + cleanStr4SQL(data['date'])        + "'," +
                "'" + cleanStr4SQL(data['text'])        + "'," +
                str(data['useful'])                     + ","  +
                str(data['funny'])                      + ","  +
                str(data['cool'])
            )
            outfile.write(review_str + '\n')

            line = f.readline()
            count_line += 1

        print(count_line)
        outfile.close()


def parseUserData():
    print("Parsing users...")
    with open('./yelp_user.JSON', 'r') as f:
        outfile = open('./yelp_user.txt', 'w')
        line = f.readline()
        count_line = 0
        while line:
            data = json.loads(line)

            user_str = (
                "'" + cleanStr4SQL(data['user_id'])      + "'," +
                "'" + cleanStr4SQL(data['name'])         + "'," +
                str(data['review_count'])                + ","  +
                "'" + cleanStr4SQL(data['yelping_since'])+ "'," +
                str(data['average_stars'])               + ","  +
                str(data['fans'])
            )
            outfile.write(user_str + '\n')

            # --- friends (separate rows) ---
            for friend_id in data.get('friends', []):
                friend_str = (
                    "'" + cleanStr4SQL(data['user_id']) + "'," +
                    "'" + cleanStr4SQL(friend_id)       + "'"
                )
                outfile.write("FRIEND|" + friend_str + '\n')

            line = f.readline()
            count_line += 1

        print(count_line)
        outfile.close()


def parseCheckinData():
    print("Parsing checkins...")
    with open('./yelp_checkin.JSON', 'r') as f:
        outfile = open('./yelp_checkin.txt', 'w')
        line = f.readline()
        count_line = 0
        while line:
            data = json.loads(line)
            business_id = data['business_id']

            for (day, hours_dict) in data['time'].items():
                for (hour, num_checkins) in hours_dict.items():
                    checkin_str = (
                        "'" + cleanStr4SQL(business_id) + "'," +
                        "'" + cleanStr4SQL(day)         + "'," +
                        "'" + cleanStr4SQL(hour)        + "'," +
                        str(num_checkins)
                    )
                    outfile.write(checkin_str + '\n')

            line = f.readline()
            count_line += 1

        print(count_line)
        outfile.close()




parseBusinessData()
parseReviewData()
parseUserData()
parseCheckinData()

print("Done! Output files: yelp_business.txt, yelp_review.txt, yelp_user.txt, yelp_checkin.txt")


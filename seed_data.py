from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
client = MongoClient(MONGO_URI)
db = client["citizen_portal"]
services_col = db["services"]

services_col.delete_many({})  # clear

# Comprehensive set of 20 ministries with subservices
docs = [
    {
        "id":"ministry_it",
        "name":{"en":"Ministry of IT & Digital Affairs","si":"තොරතුරු තාක්ෂණ අමාත්‍යංශය","ta":"தகவல் தொழில்நுட்ப அமைச்சு"},
        "subservices":[
            {"id":"it_cert","name":{"en":"IT Certificates","si":"අයිටී සහතික","ta":"ஐடி சான்றிதழ்கள்"},
             "questions":[
                 {"q":{"en":"How to apply for an IT certificate?","si":"IT සහතිකය සඳහා ඉල්ලීම් කරන ආකාරය?","ta":"ஐடி சான்றிதழுக்கு விண்ணப்பிப்பது எப்படி?"},
                  "answer":{"en":"Fill online form and upload NIC.","si":"ඔන්ලයින් ෆෝරමය පිරවුවාට සහ NIC උඩුගත කරන්න.","ta":"ஆன்லைனில் படிவத்தை நிரப்பி NIC ஐ பதிவேற்று."},
                  "downloads":["/static/forms/it_cert_form.pdf"],
                  "location":"https://maps.google.com/?q=Ministry+of+IT",
                  "instructions":"Visit the digital portal, register and submit application."}
             ]
            }
        ]
    },
    {"id":"ministry_education","name":{"en":"Ministry of Education","si":"අධ්‍යාපන අමාත්‍යංශය","ta":"கல்வி அமைச்சு"},
     "subservices":[
         {"id":"schools","name":{"en":"Schools","si":"පාසල්","ta":"பள்ளிகள்"},
          "questions":[
              {"q":{"en":"How to register a school?","si":"පාසලක් ලියා දංචි කිරීම?","ta":"பள்ளியை பதிவு செய்வது எப்படி?"},
               "answer":{"en":"Complete registration form and submit documents.","si":"ලියා දංචි ෆෝරමය පුරවා ලේඛන දමන්න.","ta":"பதிவு படிவத்தை பூர்த்தி செய்து ஆவணங்களை சமர்ப்பிக்கவும்."},
               "downloads":["/static/forms/school_reg.pdf"],
               "location":"https://maps.google.com/?q=Ministry+of+Education",
               "instructions":"Follow the guidelines on the education portal."}
          ]
         },
         {"id":"exams","name":{"en":"Exams & Results","si":"විභාග & ප්‍රතිඵල","ta":"பரீட்சைகள் மற்றும் முடிவுகள்"},
          "questions":[
              {"q":{"en":"How to apply for national exam?","si":"ජාතික විභාගයට අයදුම් කරන ආකාරය?","ta":"தேசிய தேர்விற்கு எப்படி விண்ணப்பிப்பது?"},
               "answer":{"en":"Register via examination portal.","si":"විභාග පෝර්ටල් හරහා ලියා දංචි වන්න.","ta":"பரீட்சை போர்ட்டலின் மூலம் பதிவு செய்யவும்."},
               "downloads":[], "location":"", "instructions":"Check exam schedule and fee."}
          ]
         }
     ]
    },
    {"id":"ministry_health","name":{"en":"Ministry of Health","si":"සෞඛ්‍ය අමාත්‍යංශය","ta":"சுகாதார அமைச்சு"},
     "subservices":[
         {"id":"health_general","name":{"en":"General Health Services","si":"සාමාන්‍ය සෞඛ්‍ය සේවා","ta":"பொது சுகாதார சேவைகள்"},
          "questions":[
              {"q":{"en":"How to get a medical certificate?","si":"වෛද්‍ය සහතිකයක් ලබා ගන්නේ කෙසේද?","ta":"மருத்துவ சான்றிதழ் பெறுவது எப்படி?"},
               "answer":{"en":"Visit nearest government hospital with NIC.","si":"ජාතික හැඳුනුම්පත සමඟ ආසන්නතම රජයේ රෝහල වෙත යන්න.","ta":"தேசிய அடையாள அட்டையுடன் அருகிலுள்ள அரசு மருத்துவமனைக்கு செல்லவும்."},
               "downloads":[], "location":"https://maps.google.com/?q=Government+Hospital", "instructions":"Bring NIC and previous medical records if any."}
          ]
         }
     ]
    },
    {"id":"ministry_transport","name":{"en":"Ministry of Transport","si":"ප්‍රවාහන අමාත්‍යංශය","ta":"போக்குவரத்து அமைச்சு"},
     "subservices":[
         {"id":"driving_license","name":{"en":"Driving License","si":"රියදුරු බලපත්‍රය","ta":"ஓட்டுநர் உரிமம்"},
          "questions":[
              {"q":{"en":"How to apply for a driving license?","si":"රියදුරු බලපත්‍රයක් සඳහා අයදුම් කරන්නේ කෙසේද?","ta":"ஓட்டுநர் உரிமத்திற்கு விண்ணப்பிப்பது எப்படி?"},
               "answer":{"en":"Complete application form at DMT office.","si":"DMT කාර්යාලයේ අයදුම්පත් පුරවන්න.","ta":"DMT அலுவலகத்தில் விண்ணப்ப படிவத்தை பூர்த்தி செய்யவும்."},
               "downloads":["/static/forms/driving_license.pdf"], "location":"https://maps.google.com/?q=DMT+Office", "instructions":"Bring NIC, medical certificate, and passport photos."}
          ]
         }
     ]
    },
    {"id":"ministry_imm","name":{"en":"Ministry of Immigration","si":"ආගමන හා විගමන අමාත්‍යංශය","ta":"குடிவரவு அமைச்சு"},
     "subservices":[
         {"id":"passport","name":{"en":"Passport Services","si":"ගමන් බලපත්‍ර සේවා","ta":"கடவுச்சீட்டு சேவைகள்"},
          "questions":[
              {"q":{"en":"How to apply for a passport?","si":"ගමන් බලපත්‍රයක් සඳහා අයදුම් කරන්නේ කෙසේද?","ta":"கடவுச்சீட்டுக்கு விண்ணப்பிப்பது எப்படி?"},
               "answer":{"en":"Apply online and visit immigration office for biometrics.","si":"ඔන්ලයින් අයදුම් කර ජීව මිතික සඳහා ආගමන කාර්යාලයට යන්න.","ta":"ஆன்லைனில் விண்ணப்பித்து பயோமெட்ரிக்ஸுக்காக குடிவரவு அலுவலகத்திற்கு செல்லவும்."},
               "downloads":["/static/forms/passport_form.pdf"], "location":"https://maps.google.com/?q=Immigration+Office", "instructions":"Bring birth certificate, NIC, and proof of address."}
          ]
         }
     ]
    },
    {"id":"ministry_foreign","name":{"en":"Ministry of Foreign Affairs","si":"විදේශ කටයුතු අමාත්‍යංශය","ta":"வெளியுறவு அமைச்சு"},
     "subservices":[
         {"id":"visa","name":{"en":"Visa Services","si":"වීසා සේවා","ta":"விசா சேவைகள்"},
          "questions":[
              {"q":{"en":"How to get a visa for travel?","si":"සංචාරය සඳහා වීසා ලබා ගන්නේ කෙසේද?","ta":"பயணத்திற்கு விசா பெறுவது எப்படி?"},
               "answer":{"en":"Apply through embassy website of destination country.","si":"ගමනාන්ත රටේ තානාපති කාර්යාල වෙබ් අඩවිය හරහා අයදුම් කරන්න.","ta":"இலக்கு நாட்டின் தூதரக வலைத்தளம் மூலம் விண்ணப்பிக்கவும்."},
               "downloads":[], "location":"", "instructions":"Check specific embassy requirements."}
          ]
         }
     ]
    },
    {"id":"ministry_finance","name":{"en":"Ministry of Finance","si":"මුදල් අමාත්‍යංශය","ta":"நிதி அமைச்சு"},
     "subservices":[
         {"id":"tax","name":{"en":"Tax Services","si":"බදු සේවා","ta":"வரி சேவைகள்"},
          "questions":[
              {"q":{"en":"How to file income tax?","si":"ආදායම් බදු ගොනු කරන්නේ කෙසේද?","ta":"வருமான வரி தாக்கல் செய்வது எப்படி?"},
               "answer":{"en":"Register on Inland Revenue portal and submit returns online.","si":"අභ්‍යන්තර ආදායම් පෝර්ටලයේ ලියාපදිංචි වී ඔන්ලයින් ප්‍රතිලාභ ඉදිරිපත් කරන්න.","ta":"உள்நாட்டு வருவாய் போர்ட்டலில் பதிவு செய்து ஆன்லைனில் வருமானத்தை சமர்ப்பிக்கவும்."},
               "downloads":["/static/forms/tax_form.pdf"], "location":"", "instructions":"Keep all income documents ready."}
          ]
         }
     ]
    },
    {"id":"ministry_labour","name":{"en":"Ministry of Labour","si":"කම්කරු අමාත්‍යංශය","ta":"தொழிலாளர் அமைச்சு"},
     "subservices":[
         {"id":"employment","name":{"en":"Employment Services","si":"රැකියා සේවා","ta":"வேலைவாய்ப்பு சேவைகள்"},
          "questions":[
              {"q":{"en":"How to register for job placement?","si":"රැකියා ස්ථානගත කිරීම සඳහා ලියාපදිංචි වන්නේ කෙසේද?","ta":"வேலை வாய்ப்புக்கு பதிவு செய்வது எப்படி?"},
               "answer":{"en":"Visit nearest employment exchange office.","si":"ආසන්නතම රැකියා හුවමාරු කාර්යාලයට යන්න.","ta":"அருகிலுள்ள வேலைவாய்ப்பு பரிமாற்ற அலுவலகத்திற்கு செல்லவும்."},
               "downloads":[], "location":"https://maps.google.com/?q=Employment+Office", "instructions":"Bring educational certificates and NIC."}
          ]
         }
     ]
    },
    {"id":"ministry_public","name":{"en":"Ministry of Public Administration","si":"රාජ්‍ය පරිපාලන අමාත්‍යංශය","ta":"பொது நிர்வாக அமைச்சு"},
     "subservices":[
         {"id":"public_general","name":{"en":"General Services","si":"සාමාන්‍ය සේවා","ta":"பொதுச் சேவைகள்"},
          "questions":[
              {"q":{"en":"What services are offered?","si":"ඔබට ලබාදෙන සේවාවන් මොනවාද?","ta":"கொடுக்கப்படும் சேவைகள் என்ன?"},
               "answer":{"en":"Please check the service list on the portal.","si":"පෝර්ටලයේහි සේවා ලැයිස්තුව බලන්න.","ta":"போர்ட்டலில் சேவை பட்டியலை பார்க்கவும்."},
               "downloads":[], "location":"", "instructions":"Use contact details to get more info."}
          ]
         }
     ]
    },
    {"id":"ministry_justice","name":{"en":"Ministry of Justice","si":"යුක්ති අමාත්‍යංශය","ta":"நீதி அமைச்சு"},
     "subservices":[
         {"id":"legal","name":{"en":"Legal Services","si":"නීතිමය සේවා","ta":"சட்ட சேவைகள்"},
          "questions":[
              {"q":{"en":"How to get legal aid?","si":"නීති ආධාර ලබා ගන්නේ කෙසේද?","ta":"சட்ட உதவி பெறுவது எப்படி?"},
               "answer":{"en":"Contact Legal Aid Commission.","si":"නීති ආධාර කොමිෂන් සභාව අමතන්න.","ta":"சட்ட உதவி ஆணையத்தை தொடர்பு கொள்ளவும்."},
               "downloads":[], "location":"https://maps.google.com/?q=Legal+Aid+Commission", "instructions":"Bring relevant documents and NIC."}
          ]
         }
     ]
    },
    {"id":"ministry_housing","name":{"en":"Ministry of Housing","si":"නිවාස අමාත්‍යංශය","ta":"வீட்டுவசதி அமைச்சு"},
     "subservices":[
         {"id":"housing_schemes","name":{"en":"Housing Schemes","si":"නිවාස යෝජනා ක්‍රම","ta":"வீட்டுவசதி திட்டங்கள்"},
          "questions":[
              {"q":{"en":"How to apply for government housing?","si":"රජයේ නිවාස සඳහා අයදුම් කරන්නේ කෙසේද?","ta":"அரசு வீட்டுவசதிக்கு விண்ணப்பிப்பது எப்படி?"},
               "answer":{"en":"Fill application at housing ministry office.","si":"නිවාස අමාත්‍යාංශ කාර්යාලයේ අයදුම්පත් පුරවන්න.","ta":"வீட்டுவசதி அமைச்சு அலுவலகத்தில் விண்ணப்பத்தை பூர்த்தி செய்யவும்."},
               "downloads":["/static/forms/housing_form.pdf"], "location":"https://maps.google.com/?q=Housing+Ministry", "instructions":"Bring income proof and NIC."}
          ]
         }
     ]
    },
    {"id":"ministry_agri","name":{"en":"Ministry of Agriculture","si":"කෘෂිකර්ම අමාත්‍යංශය","ta":"விவசாய அமைச்சு"},
     "subservices":[
         {"id":"farming","name":{"en":"Farming Support","si":"ගොවිතැන් සහාය","ta":"விவசாய ஆதரவு"},
          "questions":[
              {"q":{"en":"How to get farming subsidies?","si":"ගොවිතැන් සහනාධාර ලබා ගන්නේ කෙසේද?","ta":"விவசாய மானியங்களை பெறுவது எப்படி?"},
               "answer":{"en":"Register with Agrarian Service Center.","si":"ගොවිජන සේවා මධ්‍යස්ථානයේ ලියාපදිංචි වන්න.","ta":"விவசாய சேவை மையத்தில் பதிவு செய்யவும்."},
               "downloads":[], "location":"https://maps.google.com/?q=Agrarian+Service+Center", "instructions":"Bring land ownership documents."}
          ]
         }
     ]
    },
    {"id":"ministry_youth","name":{"en":"Ministry of Youth Affairs","si":"තරුණ කටයුතු අමාත්‍යංශය","ta":"இளைஞர் விவகார அமைச்சு"},
     "subservices":[
         {"id":"youth_programs","name":{"en":"Youth Programs","si":"තරුණ වැඩසටහන්","ta":"இளைஞர் திட்டங்கள்"},
          "questions":[
              {"q":{"en":"What youth programs are available?","si":"තරුණ වැඩසටහන් මොනවාද?","ta":"இளைஞர் திட்டங்கள் என்ன?"},
               "answer":{"en":"Check youth ministry website for current programs.","si":"වත්මන් වැඩසටහන් සඳහා තරුණ අමාත්‍යාංශ වෙබ් අඩවිය පරීක්ෂා කරන්න.","ta":"தற்போதைய திட்டங்களுக்கு இளைஞர் அமைச்சு வலைத்தளத்தை சரிபார்க்கவும்."},
               "downloads":[], "location":"", "instructions":"Visit youth ministry portal."}
          ]
         }
     ]
    },
    {"id":"ministry_defence","name":{"en":"Ministry of Defence","si":"ආරක්ෂක අමාත්‍යංශය","ta":"பாதுகாப்பு அமைச்சு"},
     "subservices":[
         {"id":"defence_general","name":{"en":"General Services","si":"සාමාන්‍ය සේවා","ta":"பொதுச் சேவைகள்"},
          "questions":[
              {"q":{"en":"What services are offered?","si":"ඔබට ලබාදෙන සේවාවන් මොනවාද?","ta":"கொடுக்கப்படும் சேவைகள் என்ன?"},
               "answer":{"en":"Please check the service list on the portal.","si":"පෝර්ටලයේහි සේවා ලැයිස්තුව බලන්න.","ta":"போர்ட்டலில் சேவை பட்டியலை பார்க்கவும்."},
               "downloads":[], "location":"", "instructions":"Use contact details to get more info."}
          ]
         }
     ]
    },
    {"id":"ministry_tourism","name":{"en":"Ministry of Tourism","si":"සංචාරක අමාත්‍යංශය","ta":"சுற்றுலா அமைச்சு"},
     "subservices":[
         {"id":"tourism_info","name":{"en":"Tourism Information","si":"සංචාරක තොරතුරු","ta":"சுற்றுலா தகவல்"},
          "questions":[
              {"q":{"en":"How to get tourist guide license?","si":"සංචාරක මාර්ගෝපදේශක බලපත්‍රය ලබා ගන්නේ කෙසේද?","ta":"சுற்றுலா வழிகாட்டி உரிமம் பெறுவது எப்படி?"},
               "answer":{"en":"Apply through tourism ministry website.","si":"සංචාරක අමාත්‍යාංශ වෙබ් අඩවිය හරහා අයදුම් කරන්න.","ta":"சுற்றுலா அமைச்சு வலைத்தளம் மூலம் விண்ணப்பிக்கவும்."},
               "downloads":["/static/forms/tourist_guide.pdf"], "location":"", "instructions":"Complete training course first."}
          ]
         }
     ]
    },
    {"id":"ministry_trade","name":{"en":"Ministry of Industry & Trade","si":"කර්මාන්ත හා වෙළඳ අමාත්‍යංශය","ta":"தொழில் மற்றும் வர்த்தக அமைச்சு"},
     "subservices":[
         {"id":"business_reg","name":{"en":"Business Registration","si":"ව්‍යාපාර ලියාපදිංචිය","ta":"வணிக பதிவு"},
          "questions":[
              {"q":{"en":"How to register a business?","si":"ව්‍යාපාරයක් ලියාපදිංචි කරන්නේ කෙසේද?","ta":"வணிகத்தை பதிவு செய்வது எப்படி?"},
               "answer":{"en":"Register online through ROC website.","si":"ROC වෙබ් අඩවිය හරහා ඔන්ලයින් ලියාපදිංචි වන්න.","ta":"ROC வலைத்தளம் மூலம் ஆன்லைனில் பதிவு செய்யவும்."},
               "downloads":["/static/forms/business_reg.pdf"], "location":"", "instructions":"Prepare business plan and required documents."}
          ]
         }
     ]
    },
    {"id":"ministry_energy","name":{"en":"Ministry of Power & Energy","si":"බලශක්ති අමාත්‍යංශය","ta":"மின்சாரம் மற்றும் எரிசக்தி அமைச்சு"},
     "subservices":[
         {"id":"electricity","name":{"en":"Electricity Services","si":"විදුලි සේවා","ta":"மின்சார சேவைகள்"},
          "questions":[
              {"q":{"en":"How to get new electricity connection?","si":"නව විදුලි සම්බන්ධතාවයක් ලබා ගන්නේ කෙසේද?","ta":"புதிய மின்சார இணைப்பு பெறுவது எப்படி?"},
               "answer":{"en":"Apply through CEB office.","si":"CEB කාර්යාලය හරහා අයදුම් කරන්න.","ta":"CEB அலுவலகம் மூலம் விண்ணப்பிக்கவும்."},
               "downloads":["/static/forms/electricity_form.pdf"], "location":"https://maps.google.com/?q=CEB+Office", "instructions":"Bring property ownership documents."}
          ]
         }
     ]
    },
    {"id":"ministry_water","name":{"en":"Ministry of Water Supply","si":"ජල සම්පාදන අමාත්‍යංශය","ta":"நீர் வழங்கல் அமைச்சு"},
     "subservices":[
         {"id":"water_supply","name":{"en":"Water Connection","si":"ජල සම්බන්ධතාව","ta":"நீர் இணைப்பு"},
          "questions":[
              {"q":{"en":"How to get water connection?","si":"ජල සම්බන්ධතාවයක් ලබා ගන්නේ කෙසේද?","ta":"நீர் இணைப்பு பெறுவது எப்படி?"},
               "answer":{"en":"Apply at NWSDB office.","si":"NWSDB කාර්යාලයේ අයදුම් කරන්න.","ta":"NWSDB அலுவலகத்தில் விண்ணப்பிக்கவும்."},
               "downloads":["/static/forms/water_form.pdf"], "location":"https://maps.google.com/?q=NWSDB+Office", "instructions":"Bring property documents and NIC."}
          ]
         }
     ]
    },
    {"id":"ministry_env","name":{"en":"Ministry of Environment","si":"පරිසර අමාත්‍යංශය","ta":"சுற்றுச்சூழல் அமைச்சு"},
     "subservices":[
         {"id":"env_permits","name":{"en":"Environmental Permits","si":"පාරිසරික බලපත්‍ර","ta":"சுற்றுச்சூழல் அனுமதிகள்"},
          "questions":[
              {"q":{"en":"How to get environmental clearance?","si":"පාරිසරික අනුමැතිය ලබා ගන්නේ කෙසේද?","ta":"சுற்றுச்சூழல் அனுமதி பெறுவது எப்படி?"},
               "answer":{"en":"Submit project proposal to CEA.","si":"CEA වෙත ව්‍යාපෘති යෝජනාව ඉදිරිපත් කරන්න.","ta":"CEA க்கு திட்ட முன்மொழிவை சமர்ப்பிக்கவும்."},
               "downloads":[], "location":"https://maps.google.com/?q=CEA+Office", "instructions":"Prepare environmental impact assessment."}
          ]
         }
     ]
    },
    {"id":"ministry_culture","name":{"en":"Ministry of Culture","si":"සංස්කෘතික අමාත්‍යංශය","ta":"கலாச்சார அமைச்சு"},
     "subservices":[
         {"id":"cultural_events","name":{"en":"Cultural Events","si":"සංස්කෘතික උත්සව","ta":"கலாச்சார நிகழ்வுகள்"},
          "questions":[
              {"q":{"en":"What cultural events are available?","si":"සංස්කෘතික උත්සව මොනවාද?","ta":"கலாச்சார நிகழ்வுகள் என்ன?"},
               "answer":{"en":"Check ministry website for event calendar.","si":"උත්සව දින දර්ශනය සඳහා අමාත්‍යාංශ වෙබ් අඩවිය පරීක්ෂා කරන්න.","ta":"நிகழ்வு காலண்டருக்கு அமைச்சு வலைத்தளத்தை சரிபார்க்கவும்."},
               "downloads":[], "location":"", "instructions":"Visit cultural ministry portal."}
          ]
         }
     ]
    }
]

services_col.insert_many(docs)
print(f"✅ Seeded {services_col.count_documents({})} ministries with services successfully!")

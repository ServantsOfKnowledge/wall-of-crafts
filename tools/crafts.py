"""Hand-picked craft clusters and GI-tagged villages for the Wall. Writes data/crafts.json.

Each row: id, name, kind, city, country, region, lat, lon, founded, url, about, events.
Coordinates are town or village level. `founded` is left empty: a craft has no founding day, and a made-up year
would mislead the timeline. Event months are the usual month. Rows in GI hold a Geographical Indication
registered in India (Geographical Indications of Goods Act, 1999); the full registry is on the map layer
(tools/gi.py, run weekly in GitHub Actions).
"""
import json, sys

SA, EA, EU, NA, LA, AF, OC = 'South Asia', 'East and Southeast Asia', 'Europe', 'North America', 'Latin America', 'Africa and the Middle East', 'Oceania'

def E(t, k, m=None, when=None, u=None):
    return {k2: v for k2, v in dict(t=t, k=k, m=m, when=when, u=u).items() if v is not None}

WORK = E('Visit the workshops and buy from the makers', 'open')
LOOMS = E('Visit the weavers at their looms', 'open')
MARKET = E('Village market and showrooms', 'open')

A = [
 # South Asia
 ('channapatna', 'Channapatna toys', 'wood', 'Channapatna', 'India', SA, 12.651, 77.209, None, None,
  'The “toy town” of Karnataka: wooden toys turned on lathes, coloured with lacquer and vegetable dyes.', [WORK]),
 ('kinhal', 'Kinhal craft', 'wood', 'Kinhal', 'India', SA, 15.380, 76.200, None, None,
  'Painted wooden figures and temple chariot carvings made by a few families of the Chitragara community near Koppal.', [WORK]),
 ('mysore-silk', 'Mysore silk', 'weaving', 'Mysuru', 'India', SA, 12.300, 76.640, None, None,
  'Pure silk with real gold zari, woven at the factory the Maharaja of Mysore set up in 1912.', [WORK]),
 ('ilkal', 'Ilkal sarees', 'weaving', 'Ilkal', 'India', SA, 15.960, 76.110, None, None,
  'Cotton-silk sarees whose body and border are joined by a looped weave, the “tope teni” technique.', [LOOMS]),
 ('molakalmuru', 'Molakalmuru sarees', 'weaving', 'Molakalmuru', 'India', SA, 14.720, 76.750, None, None,
  'Silk sarees with temple and animal motifs, woven in a dry corner of Chitradurga district.', [LOOMS]),
 ('navalgund', 'Navalgund durries', 'weaving', 'Navalgund', 'India', SA, 15.560, 75.370, None, None,
  'Cotton durries with bold geometric birds and trees, woven by women on vertical looms.', [LOOMS]),
 ('kasuti', 'Kasuti embroidery', 'embroidery', 'Dharwad', 'India', SA, 15.460, 75.010, None, None,
  'Counted-thread embroidery of north Karnataka, stitched so that both sides of the cloth look the same.', [WORK]),
 ('bidar', 'Bidriware', 'metal', 'Bidar', 'India', SA, 17.910, 77.520, None, None,
  'A blackened zinc alloy inlaid with silver; the black comes from soil taken from the old Bidar fort.', [WORK]),
 ('kanchipuram', 'Kanchipuram silk', 'weaving', 'Kanchipuram', 'India', SA, 12.830, 79.700, None, None,
  'Heavy temple-town silks whose border and body are woven separately and interlocked by hand.', [LOOMS]),
 ('swamimalai', 'Swamimalai bronze icons', 'metal', 'Swamimalai', 'India', SA, 10.957, 79.330, None, None,
  'Lost-wax bronze casting in the Chola tradition, with clay from the banks of the Kaveri.', [WORK]),
 ('thanjavur', 'Thanjavur paintings and dolls', 'painting', 'Thanjavur', 'India', SA, 10.787, 79.138, None, None,
  'Gilded panel paintings set with glass stones, and the rocking “thalaiyatti bommai” dolls.', [WORK]),
 ('aranmula', 'Aranmula kannadi', 'metal', 'Aranmula', 'India', SA, 9.330, 76.690, None, None,
  'Mirrors of polished metal alloy, not glass, made by a handful of families who keep the recipe.', [WORK]),
 ('balaramapuram', 'Balaramapuram handloom', 'weaving', 'Balaramapuram', 'India', SA, 8.430, 77.040, None, None,
  'Fine cotton mundu and kasavu with gold borders, woven near Thiruvananthapuram.', [LOOMS]),
 ('pochampally', 'Pochampally ikat', 'weaving', 'Bhoodan Pochampally', 'India', SA, 17.350, 78.820, None, None,
  'Tie-and-dye ikat in sharp geometric patterns; named one of the UN Tourism best tourism villages in 2021.', [LOOMS]),
 ('nirmal', 'Nirmal toys and paintings', 'wood', 'Nirmal', 'India', SA, 19.100, 78.340, None, None,
  'Light poniki wood carved into birds, fruit and figures, painted with lacquer and gold.', [WORK]),
 ('pembarthi', 'Pembarthi metal craft', 'metal', 'Pembarthi', 'India', SA, 17.720, 79.180, None, None,
  'Sheet-metal repoussé in brass and copper, from temple chariots to plaques.', [WORK]),
 ('kondapalli', 'Kondapalli toys', 'wood', 'Kondapalli', 'India', SA, 16.620, 80.540, None, None,
  'Softwood figures of village life and gods, a toy tradition some four centuries old.', [WORK]),
 ('etikoppaka', 'Etikoppaka toys', 'wood', 'Etikoppaka', 'India', SA, 17.500, 82.730, None, None,
  'Turned toys coloured with lacquer and natural dyes from seeds, bark and roots.', [WORK]),
 ('kalamkari', 'Srikalahasti kalamkari', 'painting', 'Srikalahasti', 'India', SA, 13.750, 79.700, None, None,
  'Cloth painted freehand with a bamboo pen and natural dyes, telling stories from the epics.', [WORK]),
 ('raghurajpur', 'Raghurajpur artists’ village', 'painting', 'Raghurajpur', 'India', SA, 19.850, 85.830, None, None,
  'A village where nearly every house is a studio for pattachitra, palm-leaf engraving and masks.', [E('Walk the village and visit the painters’ homes', 'open'), E('Basanta Utsav heritage festival', 'festival', 2)]),
 ('pipili', 'Pipili appliqué', 'embroidery', 'Pipili', 'India', SA, 20.110, 85.830, None, None,
  'Bright appliqué canopies, umbrellas and lanterns first made for the chariots of the Puri Rath Yatra.', [MARKET]),
 ('sambalpur', 'Sambalpuri bandha', 'weaving', 'Bargarh', 'India', SA, 21.330, 83.620, None, None,
  'Ikat of western Odisha, where the threads are tied and dyed before the pattern is woven.', [LOOMS]),
 ('bastar-dhokra', 'Bastar dhokra', 'metal', 'Kondagaon', 'India', SA, 19.590, 81.660, None, None,
  'Lost-wax brass figures of the Ghadwa community, cast much as they were in the Bronze Age.', [WORK]),
 ('panchmura', 'Bankura terracotta horses', 'pottery', 'Panchmura', 'India', SA, 23.050, 87.170, None, None,
  'Long-necked terracotta horses offered at village shrines, the emblem of Indian crafts.', [WORK]),
 ('santiniketan', 'Santiniketan leather', 'craft', 'Bolpur', 'India', SA, 23.680, 87.690, None, None,
  'Embossed and batik-dyed leather work, revived by Tagore’s rural crafts centre at Sriniketan.', [WORK, E('Poush Mela', 'festival', 12)]),
 ('baluchari', 'Baluchari sarees', 'weaving', 'Bishnupur', 'India', SA, 23.070, 87.320, None, None,
  'Silk sarees whose pallu tells a story in woven panels, in the temple town of terracotta.', [LOOMS]),
 ('madhubani', 'Madhubani painting', 'painting', 'Jitwarpur', 'India', SA, 26.360, 86.070, None, None,
  'Mithila wall painting carried onto paper; Jitwarpur is home to several national award winners.', [WORK]),
 ('bhagalpur', 'Bhagalpur silk', 'weaving', 'Bhagalpur', 'India', SA, 25.240, 86.980, None, None,
  'Tussar silk with a natural golden sheen, woven in the “Silk City” on the Ganga.', [LOOMS]),
 ('banaras', 'Banaras brocades and sarees', 'weaving', 'Varanasi', 'India', SA, 25.320, 83.010, None, None,
  'Silk brocades with gold and silver zari, woven in the lanes of Madanpura and Lallapura.', [LOOMS]),
 ('bhadohi', 'Bhadohi carpets', 'weaving', 'Bhadohi', 'India', SA, 25.400, 82.570, None, None,
  'India’s carpet belt: hand-knotted and tufted rugs made in thousands of village homes.', [WORK]),
 ('moradabad', 'Moradabad metal craft', 'metal', 'Moradabad', 'India', SA, 28.840, 78.770, None, None,
  '“Peetal Nagri”, the brass city: engraved and enamelled brassware sold all over the world.', [WORK]),
 ('firozabad', 'Firozabad glass', 'pottery', 'Firozabad', 'India', SA, 27.150, 78.390, None, None,
  'India’s city of glass, where most of the country’s glass bangles are made.', [WORK]),
 ('khurja', 'Khurja pottery', 'pottery', 'Khurja', 'India', SA, 28.250, 77.850, None, None,
  'Glazed ceramics in blues and browns from hundreds of small kilns.', [WORK]),
 ('saharanpur', 'Saharanpur wood craft', 'wood', 'Saharanpur', 'India', SA, 29.970, 77.550, None, None,
  'Carved and inlaid sheesham furniture and boxes.', [WORK]),
 ('chikankari', 'Lucknow chikankari', 'embroidery', 'Lucknow', 'India', SA, 26.850, 80.950, None, None,
  'Delicate white-on-white shadow embroidery, stitched by thousands of women across Lucknow.', [WORK]),
 ('nizamabad', 'Nizamabad black pottery', 'pottery', 'Nizamabad', 'India', SA, 26.050, 83.000, None, None,
  'Shiny black pots with silver-coloured patterns, made in a village near Azamgarh.', [WORK]),
 ('sanganer', 'Sanganeri block printing', 'embroidery', 'Sanganer', 'India', SA, 26.820, 75.790, None, None,
  'Fine floral hand-block prints on white grounds, and a centre of handmade paper.', [WORK]),
 ('bagru', 'Bagru block printing', 'embroidery', 'Bagru', 'India', SA, 26.810, 75.540, None, None,
  'Earthy block prints made with mud resist (dabu) and natural dyes by the Chhipa community.', [WORK]),
 ('jaipur-blue', 'Jaipur blue pottery', 'pottery', 'Jaipur', 'India', SA, 26.910, 75.790, None, None,
  'Pottery made from quartz paste rather than clay, in Persian blues; Jaipur is a UNESCO Creative City of Crafts and Folk Art.', [WORK]),
 ('molela', 'Molela clay work', 'pottery', 'Molela', 'India', SA, 24.950, 73.800, None, None,
  'Terracotta plaques of folk deities, made by potters near Nathdwara for village shrines.', [WORK]),
 ('bhujodi', 'Bhujodi weavers’ village', 'weaving', 'Bhujodi', 'India', SA, 23.210, 69.700, None, None,
  'Vankar weavers of Kutch making woollen shawls and blankets, near the Shrujan embroidery museum.', [LOOMS]),
 ('ajrakhpur', 'Ajrakhpur', 'embroidery', 'Ajrakhpur', 'India', SA, 23.190, 69.740, None, None,
  'A village built by Khatri block printers after the 2001 earthquake to keep ajrakh printing alive.', [WORK]),
 ('patan', 'Patan patola', 'weaving', 'Patan', 'India', SA, 23.850, 72.120, None, None,
  'Double ikat silk, where both warp and weft are dyed before weaving; a sari can take months.', [LOOMS]),
 ('chanderi', 'Chanderi fabric', 'weaving', 'Chanderi', 'India', SA, 24.710, 78.140, None, None,
  'Sheer silk-cotton weaves with gold buttis, in a hill town of old forts.', [LOOMS]),
 ('maheshwar', 'Maheshwari sarees', 'weaving', 'Maheshwar', 'India', SA, 22.180, 75.590, None, None,
  'Light cotton and silk sarees on the Narmada, a weaving town revived by Ahilyabai Holkar.', [LOOMS]),
 ('paithan', 'Paithani sarees', 'weaving', 'Paithan', 'India', SA, 19.480, 75.380, None, None,
  'Silk sarees with tapestry-woven peacock pallus, made since the Satavahana age.', [LOOMS]),
 ('kolhapuri', 'Kolhapuri chappals', 'craft', 'Kolhapur', 'India', SA, 16.700, 74.240, None, None,
  'Hand-stitched vegetable-tanned leather sandals made by cobbler families of Maharashtra and Karnataka.', [WORK]),
 ('srinagar', 'Kashmir pashmina and crafts', 'weaving', 'Srinagar', 'India', SA, 34.080, 74.800, None, None,
  'Pashmina, kani shawls, papier-mâché and walnut carving; Srinagar is a UNESCO Creative City of Crafts and Folk Art.', [WORK]),
 ('kullu', 'Kullu shawls', 'weaving', 'Kullu', 'India', SA, 31.960, 77.110, None, None,
  'Woollen shawls with bright geometric borders, woven in the valley’s villages.', [LOOMS, E('Kullu Dussehra fair', 'festival', 10)]),
 ('sualkuchi', 'Sualkuchi silk village', 'weaving', 'Sualkuchi', 'India', SA, 26.170, 91.570, None, None,
  'The “Manchester of Assam”, where muga, pat and eri silk are woven in nearly every home.', [LOOMS]),
 ('majuli', 'Majuli masks', 'wood', 'Majuli', 'India', SA, 26.950, 94.170, None, None,
  'Masks of bamboo, clay and cloth made in the Vaishnava monasteries of the river island for Bhaona plays.', [WORK, E('Raas festival', 'festival', 11)]),
 ('multan', 'Multan blue pottery', 'pottery', 'Multan', 'Pakistan', SA, 30.200, 71.470, None, None,
  'Kashigari tiles and pottery in cobalt and turquoise, seen on the city’s shrines.', [WORK]),
 ('jamdani', 'Jamdani weaving', 'weaving', 'Rupganj', 'Bangladesh', SA, 23.800, 90.560, None, None,
  'Fine muslin with patterns woven in by hand; Bangladesh’s first Geographical Indication, on UNESCO’s list since 2013.', [LOOMS]),
 ('ambalangoda', 'Ambalangoda masks', 'wood', 'Ambalangoda', 'Sri Lanka', SA, 6.235, 80.054, None, None,
  'Carved and painted masks for kolam dances and healing rituals, with a mask museum.', [WORK]),
 ('bhaktapur', 'Bhaktapur Pottery Square', 'pottery', 'Bhaktapur', 'Nepal', SA, 27.671, 85.427, None, None,
  'Potters throw pots on hand-spun wheels and dry them in the open square of the old city.', [WORK]),

 # East and Southeast Asia
 ('jingdezhen', 'Jingdezhen porcelain', 'pottery', 'Jingdezhen', 'China', EA, 29.290, 117.210, None, None,
  'The porcelain capital for a thousand years, still full of workshops; a UNESCO Creative City of Crafts and Folk Art.', [WORK]),
 ('yixing', 'Yixing teapots', 'pottery', 'Yixing', 'China', EA, 31.360, 119.820, None, None,
  'Unglazed zisha clay teapots, said to remember every tea brewed in them.', [WORK]),
 ('suzhou-embroidery', 'Suzhou embroidery', 'embroidery', 'Zhenhu', 'China', EA, 31.300, 120.420, None, None,
  'Silk embroidery so fine it can be double-sided, stitched in a town of embroidery studios.', [WORK]),
 ('dehua', 'Dehua white porcelain', 'pottery', 'Dehua', 'China', EA, 25.490, 118.240, None, None,
  'Ivory-white “blanc de Chine” figures, exported along the maritime Silk Road.', [WORK]),
 ('arita', 'Arita porcelain', 'pottery', 'Arita', 'Japan', EA, 33.190, 129.880, None, None,
  'Japan’s first porcelain town, exporting Imari ware to Europe from the 17th century.', [WORK, E('Arita Ceramic Fair', 'festival', 5)]),
 ('kanazawa', 'Kanazawa gold leaf and crafts', 'metal', 'Kanazawa', 'Japan', EA, 36.560, 136.660, None, None,
  'Nearly all of Japan’s gold leaf is beaten here; a UNESCO Creative City of Crafts and Folk Art.', [WORK]),
 ('wajima', 'Wajima lacquer', 'wood', 'Wajima', 'Japan', EA, 37.390, 136.900, None, None,
  'Lacquerware built up in dozens of coats, rebuilding after the 2024 Noto earthquake.', [WORK]),
 ('mashiko', 'Mashiko pottery', 'pottery', 'Mashiko', 'Japan', EA, 36.470, 140.090, None, None,
  'A potters’ town made famous by Shoji Hamada and the mingei folk-craft movement.', [WORK, E('Mashiko Pottery Fair', 'festival', 5), E('Mashiko Pottery Fair (autumn)', 'festival', 11)]),
 ('nishijin', 'Nishijin weaving', 'weaving', 'Kyoto', 'Japan', EA, 35.030, 135.750, None, None,
  'Kyoto’s silk brocade district, weaving obi and kimono cloth for over five centuries.', [LOOMS]),
 ('icheon', 'Icheon ceramics', 'pottery', 'Icheon', 'South Korea', EA, 37.280, 127.440, None, None,
  'Celadon and white porcelain kilns; a UNESCO Creative City of Crafts and Folk Art.', [WORK, E('Icheon Ceramic Festival', 'festival', 5)]),
 ('bat-trang', 'Bát Tràng ceramic village', 'pottery', 'Bát Tràng', 'Vietnam', EA, 20.977, 105.913, None, None,
  'A pottery village by the Red River near Hanoi, making ceramics for some five centuries.', [WORK]),
 ('van-phuc', 'Vạn Phúc silk village', 'weaving', 'Hà Đông', 'Vietnam', EA, 20.980, 105.770, None, None,
  'A silk-weaving village on the edge of Hanoi, its lanes lined with looms and shops.', [LOOMS]),
 ('bo-sang', 'Bo Sang umbrella village', 'craft', 'Bo Sang', 'Thailand', EA, 18.765, 99.080, None, None,
  'Paper and cotton umbrellas painted by hand, near Chiang Mai, a UNESCO Creative City of Crafts and Folk Art.', [WORK, E('Bo Sang Umbrella Festival', 'festival', 1)]),
 ('pekalongan', 'Pekalongan batik', 'embroidery', 'Pekalongan', 'Indonesia', EA, -6.890, 109.670, None, None,
  'Coastal batik in bright colours, with a batik museum; a UNESCO Creative City of Crafts and Folk Art.', [WORK]),
 ('celuk', 'Celuk silver village', 'metal', 'Celuk', 'Indonesia', EA, -8.600, 115.270, None, None,
  'Balinese silversmiths making filigree and granulated jewellery.', [WORK]),
 ('kasongan', 'Kasongan pottery village', 'pottery', 'Kasongan', 'Indonesia', EA, -7.850, 110.340, None, None,
  'Earthenware potters south of Yogyakarta, from water jars to giant garden pieces.', [WORK]),

 # Europe
 ('murano', 'Murano glass', 'pottery', 'Murano', 'Italy', EU, 45.458, 12.353, None, None,
  'Venice moved its glass furnaces to this island in 1291; the glassblowers still work there.', [WORK]),
 ('cremona', 'Cremona violin making', 'instrument', 'Cremona', 'Italy', EU, 45.133, 10.024, None, None,
  'The town of Stradivari and Amati, with workshops still making violins by hand; on UNESCO’s intangible heritage list.', [WORK, E('Cremona Musica fair', 'festival', 9)]),
 ('val-gardena', 'Val Gardena woodcarving', 'wood', 'Ortisei', 'Italy', EU, 46.570, 11.670, None, None,
  'Alpine valley of woodcarvers, making toys and saints since the 17th century.', [WORK]),
 ('delft', 'Delftware', 'pottery', 'Delft', 'Netherlands', EU, 52.010, 4.360, None, None,
  'Blue and white tin-glazed pottery, made to rival Chinese porcelain; one factory remains from the 17th century.', [WORK]),
 ('seiffen', 'Seiffen wooden toys', 'wood', 'Seiffen', 'Germany', EU, 50.650, 13.450, None, None,
  'The Ore Mountains’ toy village, known for nutcrackers, smokers and ring-turned animals.', [WORK, E('Christmas market', 'festival', 12)]),
 ('solingen', 'Solingen blades', 'metal', 'Solingen', 'Germany', EU, 51.170, 7.080, None, None,
  'The “City of Blades”; the name Solingen on a knife is protected by law.', [WORK]),
 ('mittenwald', 'Mittenwald violin making', 'instrument', 'Mittenwald', 'Germany', EU, 47.440, 11.260, None, None,
  'An alpine village of violin makers since the 17th century, with a violin-making school.', [WORK]),
 ('limoges', 'Limoges porcelain', 'pottery', 'Limoges', 'France', EU, 45.830, 1.260, None, None,
  'Porcelain from local kaolin since the 18th century; a UNESCO Creative City of Crafts and Folk Art.', [WORK]),
 ('aubusson', 'Aubusson tapestry', 'weaving', 'Aubusson', 'France', EU, 45.956, 2.168, None, None,
  'Tapestries woven on low-warp looms, on UNESCO’s intangible heritage list, with a tapestry museum.', [LOOMS]),
 ('gzhel', 'Gzhel ceramics', 'pottery', 'Gzhel', 'Russia', EU, 55.630, 38.300, None, None,
  'Cobalt blue on white ceramics from the villages south-east of Moscow.', [WORK]),
 ('khokhloma', 'Khokhloma painting', 'wood', 'Semyonov', 'Russia', EU, 56.790, 44.490, None, None,
  'Wooden tableware painted red and black on gold, made without any gold.', [WORK]),
 ('herend', 'Herend porcelain', 'pottery', 'Herend', 'Hungary', EU, 47.130, 17.750, None, None,
  'Hand-painted porcelain from a manufactory founded in 1826, with a visitor centre.', [WORK]),
 ('talavera-reina', 'Talavera de la Reina ceramics', 'pottery', 'Talavera de la Reina', 'Spain', EU, 39.960, -4.830, None, None,
  'Tin-glazed ceramics shared with Puebla in Mexico, on UNESCO’s intangible heritage list.', [WORK]),

 # Africa and the Middle East
 ('iznik', 'İznik tiles', 'pottery', 'İznik', 'Turkey', AF, 40.430, 29.720, None, None,
  'The tiles of Ottoman mosques, revived by a foundation after centuries of silence.', [WORK]),
 ('isfahan', 'Isfahan handicrafts', 'metal', 'Isfahan', 'Iran', AF, 32.657, 51.677, None, None,
  'Engraved metal, enamel, block-printed cloth and miniatures in the bazaar; a UNESCO Creative City of Crafts and Folk Art.', [MARKET]),
 ('fez', 'Fez tanneries', 'craft', 'Fez', 'Morocco', AF, 34.066, -4.973, None, None,
  'Stone vats of dye where leather has been tanned the same way for centuries, in the old medina.', [WORK]),
 ('bonwire', 'Bonwire kente', 'weaving', 'Bonwire', 'Ghana', AF, 6.795, -1.447, None, None,
  'The Asante village where kente cloth is woven in narrow strips on horizontal looms.', [LOOMS, E('Bonwire Kente Festival', 'festival')]),
 ('kofar-mata', 'Kofar Mata dye pits', 'embroidery', 'Kano', 'Nigeria', AF, 11.995, 8.507, None, None,
  'Indigo dye pits in old Kano, said to have been in use since the 15th century.', [WORK]),
 ('tabaka', 'Tabaka soapstone', 'craft', 'Tabaka', 'Kenya', AF, -0.770, 34.730, None, None,
  'Kisii soapstone carved into bowls and figures by families who quarry it nearby.', [WORK]),

 # North America
 ('santa-fe', 'Santa Fe folk art', 'craft', 'Santa Fe', 'United States', NA, 35.687, -105.940, None, None,
  'Home of the International Folk Art Market and the Museum of International Folk Art; a UNESCO Creative City of Crafts and Folk Art.', [E('International Folk Art Market', 'festival', 7, None, 'https://folkartmarket.org')]),
 ('paducah', 'Paducah quilting', 'embroidery', 'Paducah', 'United States', NA, 37.080, -88.600, None, None,
  'Quilt City USA, home of the National Quilt Museum; a UNESCO Creative City of Crafts and Folk Art.', [E('AQS QuiltWeek', 'festival', 4)]),

 # Latin America
 ('teotitlan', 'Teotitlán del Valle rugs', 'weaving', 'Teotitlán del Valle', 'Mexico', LA, 17.030, -96.520, None, None,
  'Zapotec weavers making wool rugs on treadle looms with cochineal and indigo dyes.', [LOOMS]),
 ('tilcajete', 'San Martín Tilcajete alebrijes', 'wood', 'San Martín Tilcajete', 'Mexico', LA, 16.860, -96.690, None, None,
  'Fantastical painted animals carved from copal wood in family workshops.', [WORK]),
 ('puebla', 'Talavera of Puebla', 'pottery', 'Puebla', 'Mexico', LA, 19.040, -98.200, None, None,
  'Tin-glazed pottery protected by a Mexican designation of origin and on UNESCO’s intangible heritage list.', [WORK]),
 ('paracho', 'Paracho guitars', 'instrument', 'Paracho', 'Mexico', LA, 19.650, -102.060, None, None,
  'A town of guitar makers in Michoacán, with a national guitar fair.', [WORK, E('Feria Nacional de la Guitarra', 'festival', 8)]),
 ('otavalo', 'Otavalo market', 'weaving', 'Otavalo', 'Ecuador', LA, 0.234, -78.260, None, None,
  'Kichwa weavers’ market, one of the largest craft markets in South America, busiest on Saturdays.', [MARKET]),
 ('montecristi', 'Montecristi toquilla hats', 'weaving', 'Montecristi', 'Ecuador', LA, -1.045, -80.660, None, None,
  'The real “Panama” hats, woven from toquilla straw; on UNESCO’s intangible heritage list.', [WORK]),
 ('chordeleg', 'Chordeleg filigree', 'metal', 'Chordeleg', 'Ecuador', LA, -2.920, -78.780, None, None,
  'A town of silver and gold filigree jewellers in the southern Andes.', [WORK]),
 ('taquile', 'Taquile textiles', 'weaving', 'Taquile', 'Peru', LA, -15.770, -69.690, None, None,
  'An island in Lake Titicaca where men knit and women weave; on UNESCO’s intangible heritage list.', [WORK]),
 ('raquira', 'Ráquira pottery', 'pottery', 'Ráquira', 'Colombia', LA, 5.540, -73.630, None, None,
  'Colombia’s pottery capital, painted houses and workshops of clay.', [WORK]),

 # Oceania
 ('papunya', 'Papunya painting', 'painting', 'Papunya', 'Australia', OC, -23.210, 131.920, None, None,
  'Where the Western Desert dot-painting movement began in 1971, owned today by its artists.', [WORK]),
]

# Holds a Geographical Indication registered in India.
GI = {'channapatna', 'kinhal', 'mysore-silk', 'ilkal', 'molakalmuru', 'navalgund', 'kasuti', 'bidar', 'kanchipuram', 'swamimalai', 'thanjavur', 'aranmula',
      'balaramapuram', 'pochampally', 'nirmal', 'pembarthi', 'kondapalli', 'etikoppaka', 'kalamkari', 'raghurajpur', 'pipili', 'sambalpur', 'bastar-dhokra',
      'panchmura', 'santiniketan', 'baluchari', 'madhubani', 'bhagalpur', 'banaras', 'bhadohi', 'moradabad', 'firozabad', 'khurja', 'saharanpur', 'chikankari',
      'nizamabad', 'sanganer', 'bagru', 'jaipur-blue', 'molela', 'bhujodi', 'ajrakhpur', 'patan', 'chanderi', 'maheshwar', 'paithan', 'kolhapuri', 'srinagar',
      'kullu', 'sualkuchi', 'majuli'}

# Days for crafts and makers.
DAYS = [
 E('Surajkund International Crafts Mela, Faridabad', 'day', 2),
 E('World Crafts Day (10 June)', 'day', 6),
 E('International Folk Art Market, Santa Fe', 'day', 7, None, 'https://folkartmarket.org'),
 E('National Handloom Day in India (7 August)', 'day', 8),
 E('India International Trade Fair, New Delhi: state craft pavilions', 'day', 11),
 E('All India Handicrafts Week (8–14 December)', 'day', 12),
]

# One thing to look for: shown on the Treasures deck and the back of each card.
TREASURE = {
    'patan': 'A double-ikat sari, both warp and weft tied and dyed to the pattern before a single thread is woven.',
    'aranmula': 'A mirror of metal that reflects from its front surface, with no glass and no double image.',
    'murano': 'The glassblowers were once forbidden to leave the Venetian Republic, to keep their secrets.',
    'panchmura': 'The long-necked Bankura horse, chosen as the logo of the All India Handicrafts Board.',
    'bidar': 'Black alloy made black with soil from Bidar fort, which is said to have never seen sunlight.',
}


def build(out):
    keys = 'id name kind city country region lat lon founded url about events'.split()
    rows = [dict(zip(keys, r)) for r in A]
    ids = [r['id'] for r in rows]
    assert len(ids) == len(set(ids)), 'duplicate id'
    assert not (GI - set(ids)) and not (set(TREASURE) - set(ids)), (GI - set(ids), set(TREASURE) - set(ids))
    for r in rows:
        if r['id'] in TREASURE: r['treasure'] = TREASURE[r['id']]
        r['own'] = 'gi' if r['id'] in GI else 'craft'
        assert -90 <= r['lat'] <= 90 and -180 <= r['lon'] <= 180, r['id']
        for e in r['events']:
            assert e.get('m') is None or 1 <= e['m'] <= 12, r['id']
    json.dump({'crafts': [{k: v for k, v in r.items() if v is not None} for r in rows], 'days': DAYS}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(rows), 'crafts', len({r['country'] for r in rows}), 'countries', len(GI), 'GI-tagged')

if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'data/crafts.json')

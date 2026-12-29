{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "a4b43c14-c51f-4c90-b01a-f5318bb950c4",
   "metadata": {},
   "source": [
    "# WEEK 1\n",
    "\n",
    "Data Exploration & Preprocessing"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "5a230928-d406-4602-b993-dd1287fe396f",
   "metadata": {},
   "source": [
    "# 1. Load the Dataset"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "3e0e6459-8416-4a55-9a48-22fa84af7dfc",
   "metadata": {},
   "outputs": [],
   "source": [
    "import pandas as pd\n",
    "import numpy as np\n",
    "import matplotlib.pyplot as plt\n",
    "import seaborn as sns\n",
    "\n",
    "# Loading the dataset\n",
    "\n",
    "used_cars_dataset = pd.read_csv(r\"C:\\Users\\OandR\\Downloads\\Capstone Project Zaio\\used_cars_dataset.csv\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "33800e07-3660-4857-9a3c-9708cb42478b",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "Brand",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "model",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "Year",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "Age",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "kmDriven",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "Transmission",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "Owner",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "FuelType",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "PostedDate",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "AdditionInfo",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "AskPrice",
         "rawType": "str",
         "type": "string"
        }
       ],
       "ref": "35213e25-3a03-49ca-b1ff-4ff0d45885fa",
       "rows": [
        [
         "0",
         null,
         null,
         "2001.0",
         "23.0",
         "98,000 km",
         null,
         null,
         "Unknown",
         "Nov-24",
         "Honda City v teck in mint condition, valid genuine car,",
         "₹ 1,95,000"
        ],
        [
         "1",
         "Toyota",
         null,
         null,
         "15.0",
         "190000.0 km",
         "Manual",
         null,
         "Diesel",
         "Jul-24",
         "Toyota Innova 2.5 G (Diesel) 7 Seater, 2009, Diesel",
         "₹ 3,75,000"
        ],
        [
         "2",
         "Volkswagen",
         null,
         "2010.0",
         null,
         null,
         "Manual",
         "first",
         null,
         "Nov-24",
         "Volkswagen Vento 2010-2013 Diesel Breeze, 2010, Diesel",
         "₹ 1,84,999"
        ],
        [
         "3",
         null,
         "Swift",
         "2017.0",
         "7.0",
         null,
         "Manual",
         "second",
         "Unknown",
         null,
         "Maruti Suzuki Swift 2017 Diesel Good Condition",
         "₹ 5,65,000"
        ],
        [
         "4",
         "Maruti Suzuki",
         null,
         "2019.0",
         "5.0",
         null,
         "Automatic",
         null,
         "Unknown",
         "Nov-24",
         "Maruti Suzuki Baleno Alpha CVT, 2019, Petrol",
         "₹ 6,85,000"
        ]
       ],
       "shape": {
        "columns": 11,
        "rows": 5
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>Brand</th>\n",
       "      <th>model</th>\n",
       "      <th>Year</th>\n",
       "      <th>Age</th>\n",
       "      <th>kmDriven</th>\n",
       "      <th>Transmission</th>\n",
       "      <th>Owner</th>\n",
       "      <th>FuelType</th>\n",
       "      <th>PostedDate</th>\n",
       "      <th>AdditionInfo</th>\n",
       "      <th>AskPrice</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>NaN</td>\n",
       "      <td>NaN</td>\n",
       "      <td>2001.0</td>\n",
       "      <td>23.0</td>\n",
       "      <td>98,000 km</td>\n",
       "      <td>NaN</td>\n",
       "      <td>NaN</td>\n",
       "      <td>Unknown</td>\n",
       "      <td>Nov-24</td>\n",
       "      <td>Honda City v teck in mint condition, valid gen...</td>\n",
       "      <td>₹ 1,95,000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>Toyota</td>\n",
       "      <td>NaN</td>\n",
       "      <td>NaN</td>\n",
       "      <td>15.0</td>\n",
       "      <td>190000.0 km</td>\n",
       "      <td>Manual</td>\n",
       "      <td>NaN</td>\n",
       "      <td>Diesel</td>\n",
       "      <td>Jul-24</td>\n",
       "      <td>Toyota Innova 2.5 G (Diesel) 7 Seater, 2009, D...</td>\n",
       "      <td>₹ 3,75,000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>Volkswagen</td>\n",
       "      <td>NaN</td>\n",
       "      <td>2010.0</td>\n",
       "      <td>NaN</td>\n",
       "      <td>NaN</td>\n",
       "      <td>Manual</td>\n",
       "      <td>first</td>\n",
       "      <td>NaN</td>\n",
       "      <td>Nov-24</td>\n",
       "      <td>Volkswagen Vento 2010-2013 Diesel Breeze, 2010...</td>\n",
       "      <td>₹ 1,84,999</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>NaN</td>\n",
       "      <td>Swift</td>\n",
       "      <td>2017.0</td>\n",
       "      <td>7.0</td>\n",
       "      <td>NaN</td>\n",
       "      <td>Manual</td>\n",
       "      <td>second</td>\n",
       "      <td>Unknown</td>\n",
       "      <td>NaN</td>\n",
       "      <td>Maruti Suzuki Swift 2017 Diesel Good Condition</td>\n",
       "      <td>₹ 5,65,000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4</th>\n",
       "      <td>Maruti Suzuki</td>\n",
       "      <td>NaN</td>\n",
       "      <td>2019.0</td>\n",
       "      <td>5.0</td>\n",
       "      <td>NaN</td>\n",
       "      <td>Automatic</td>\n",
       "      <td>NaN</td>\n",
       "      <td>Unknown</td>\n",
       "      <td>Nov-24</td>\n",
       "      <td>Maruti Suzuki Baleno Alpha CVT, 2019, Petrol</td>\n",
       "      <td>₹ 6,85,000</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "           Brand  model    Year   Age     kmDriven Transmission   Owner  \\\n",
       "0            NaN    NaN  2001.0  23.0    98,000 km          NaN     NaN   \n",
       "1         Toyota    NaN     NaN  15.0  190000.0 km       Manual     NaN   \n",
       "2     Volkswagen    NaN  2010.0   NaN          NaN       Manual   first   \n",
       "3            NaN  Swift  2017.0   7.0          NaN       Manual  second   \n",
       "4  Maruti Suzuki    NaN  2019.0   5.0          NaN    Automatic     NaN   \n",
       "\n",
       "  FuelType PostedDate                                       AdditionInfo  \\\n",
       "0  Unknown     Nov-24  Honda City v teck in mint condition, valid gen...   \n",
       "1   Diesel     Jul-24  Toyota Innova 2.5 G (Diesel) 7 Seater, 2009, D...   \n",
       "2      NaN     Nov-24  Volkswagen Vento 2010-2013 Diesel Breeze, 2010...   \n",
       "3  Unknown        NaN     Maruti Suzuki Swift 2017 Diesel Good Condition   \n",
       "4  Unknown     Nov-24       Maruti Suzuki Baleno Alpha CVT, 2019, Petrol   \n",
       "\n",
       "     AskPrice  \n",
       "0  ₹ 1,95,000  \n",
       "1  ₹ 3,75,000  \n",
       "2  ₹ 1,84,999  \n",
       "3  ₹ 5,65,000  \n",
       "4  ₹ 6,85,000  "
      ]
     },
     "execution_count": 2,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "used_cars_dataset.head()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "951130ca-0fd1-4655-98b0-f8f90c35e5a6",
   "metadata": {},
   "source": [
    "# 2. Performing EDA "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "0e7f02f6-1e8d-4fe1-b96f-d23e49986dfb",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "<class 'pandas.DataFrame'>\n",
      "RangeIndex: 24575 entries, 0 to 24574\n",
      "Data columns (total 11 columns):\n",
      " #   Column        Non-Null Count  Dtype  \n",
      "---  ------        --------------  -----  \n",
      " 0   Brand         19306 non-null  str    \n",
      " 1   model         14144 non-null  str    \n",
      " 2   Year          19396 non-null  float64\n",
      " 3   Age           18600 non-null  float64\n",
      " 4   kmDriven      18344 non-null  str    \n",
      " 5   Transmission  18653 non-null  str    \n",
      " 6   Owner         13949 non-null  str    \n",
      " 7   FuelType      19336 non-null  str    \n",
      " 8   PostedDate    18355 non-null  str    \n",
      " 9   AdditionInfo  24575 non-null  str    \n",
      " 10  AskPrice      24575 non-null  str    \n",
      "dtypes: float64(2), str(9)\n",
      "memory usage: 4.2 MB\n"
     ]
    }
   ],
   "source": [
    "used_cars_dataset.info()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "34dbc63a-4a13-4b7e-8829-4390189d3d98",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "(24575, 11)"
      ]
     },
     "execution_count": 4,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "used_cars_dataset.shape"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "9c70cc89-7bf0-4fa4-b47a-85fdb71ea365",
   "metadata": {},
   "source": [
    "# Missing Values"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "e6289a7d-5280-4a11-b916-b8b0bf475a39",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "0",
         "rawType": "int64",
         "type": "integer"
        }
       ],
       "ref": "54831aaf-ddd7-4c1f-acd1-8c41123d1b2a",
       "rows": [
        [
         "Brand",
         "5269"
        ],
        [
         "model",
         "10431"
        ],
        [
         "Year",
         "5179"
        ],
        [
         "Age",
         "5975"
        ],
        [
         "kmDriven",
         "6231"
        ],
        [
         "Transmission",
         "5922"
        ],
        [
         "Owner",
         "10626"
        ],
        [
         "FuelType",
         "5239"
        ],
        [
         "PostedDate",
         "6220"
        ],
        [
         "AdditionInfo",
         "0"
        ],
        [
         "AskPrice",
         "0"
        ]
       ],
       "shape": {
        "columns": 1,
        "rows": 11
       }
      },
      "text/plain": [
       "Brand            5269\n",
       "model           10431\n",
       "Year             5179\n",
       "Age              5975\n",
       "kmDriven         6231\n",
       "Transmission     5922\n",
       "Owner           10626\n",
       "FuelType         5239\n",
       "PostedDate       6220\n",
       "AdditionInfo        0\n",
       "AskPrice            0\n",
       "dtype: int64"
      ]
     },
     "execution_count": 5,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "used_cars_dataset.isnull().sum()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "c4c04095-5256-414d-ac24-26a7a717e11e",
   "metadata": {},
   "source": [
    "# Identifying missing values/data per column starting with the brand column"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "ad9c5285-f80d-4090-af95-a57a388548df",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "Brand",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "model",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "Year",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "Age",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "kmDriven",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "Transmission",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "Owner",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "FuelType",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "PostedDate",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "AdditionInfo",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "AskPrice",
         "rawType": "str",
         "type": "string"
        }
       ],
       "ref": "1caa2a0b-ba93-449d-813c-6625ea2ee362",
       "rows": [
        [
         "0",
         null,
         null,
         "2001.0",
         "23.0",
         "98,000 km",
         null,
         null,
         "Unknown",
         "Nov-24",
         "Honda City v teck in mint condition, valid genuine car,",
         "₹ 1,95,000"
        ],
        [
         "3",
         null,
         "Swift",
         "2017.0",
         "7.0",
         null,
         "Manual",
         "second",
         "Unknown",
         null,
         "Maruti Suzuki Swift 2017 Diesel Good Condition",
         "₹ 5,65,000"
        ],
        [
         "11",
         null,
         null,
         null,
         "3.0",
         "25,000 km",
         "Automatic",
         null,
         null,
         "Nov-24",
         "Kia Carnival Premium 8 STR, 2021, Diesel",
         "₹ 29,00,000"
        ],
        [
         "25",
         null,
         "Hector",
         "9999.0",
         "5.0",
         "32,618 km",
         null,
         null,
         "Petrol",
         "Oct-24",
         "MG Hector, 2019, Petrol",
         "₹ 12,50,000"
        ],
        [
         "26",
         null,
         "Swift-Dzire",
         null,
         null,
         "70,000 km",
         "Manual",
         null,
         "Diesel",
         "Nov-24",
         "Maruti Suzuki Swift Dzire Vdi BSIV, 2012, Diesel",
         "₹ 3,15,000"
        ]
       ],
       "shape": {
        "columns": 11,
        "rows": 5
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>Brand</th>\n",
       "      <th>model</th>\n",
       "      <th>Year</th>\n",
       "      <th>Age</th>\n",
       "      <th>kmDriven</th>\n",
       "      <th>Transmission</th>\n",
       "      <th>Owner</th>\n",
       "      <th>FuelType</th>\n",
       "      <th>PostedDate</th>\n",
       "      <th>AdditionInfo</th>\n",
       "      <th>AskPrice</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>NaN</td>\n",
       "      <td>NaN</td>\n",
       "      <td>2001.0</td>\n",
       "      <td>23.0</td>\n",
       "      <td>98,000 km</td>\n",
       "      <td>NaN</td>\n",
       "      <td>NaN</td>\n",
       "      <td>Unknown</td>\n",
       "      <td>Nov-24</td>\n",
       "      <td>Honda City v teck in mint condition, valid gen...</td>\n",
       "      <td>₹ 1,95,000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>NaN</td>\n",
       "      <td>Swift</td>\n",
       "      <td>2017.0</td>\n",
       "      <td>7.0</td>\n",
       "      <td>NaN</td>\n",
       "      <td>Manual</td>\n",
       "      <td>second</td>\n",
       "      <td>Unknown</td>\n",
       "      <td>NaN</td>\n",
       "      <td>Maruti Suzuki Swift 2017 Diesel Good Condition</td>\n",
       "      <td>₹ 5,65,000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>11</th>\n",
       "      <td>NaN</td>\n",
       "      <td>NaN</td>\n",
       "      <td>NaN</td>\n",
       "      <td>3.0</td>\n",
       "      <td>25,000 km</td>\n",
       "      <td>Automatic</td>\n",
       "      <td>NaN</td>\n",
       "      <td>NaN</td>\n",
       "      <td>Nov-24</td>\n",
       "      <td>Kia Carnival Premium 8 STR, 2021, Diesel</td>\n",
       "      <td>₹ 29,00,000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>25</th>\n",
       "      <td>NaN</td>\n",
       "      <td>Hector</td>\n",
       "      <td>9999.0</td>\n",
       "      <td>5.0</td>\n",
       "      <td>32,618 km</td>\n",
       "      <td>NaN</td>\n",
       "      <td>NaN</td>\n",
       "      <td>Petrol</td>\n",
       "      <td>Oct-24</td>\n",
       "      <td>MG Hector, 2019, Petrol</td>\n",
       "      <td>₹ 12,50,000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>26</th>\n",
       "      <td>NaN</td>\n",
       "      <td>Swift-Dzire</td>\n",
       "      <td>NaN</td>\n",
       "      <td>NaN</td>\n",
       "      <td>70,000 km</td>\n",
       "      <td>Manual</td>\n",
       "      <td>NaN</td>\n",
       "      <td>Diesel</td>\n",
       "      <td>Nov-24</td>\n",
       "      <td>Maruti Suzuki Swift Dzire Vdi BSIV, 2012, Diesel</td>\n",
       "      <td>₹ 3,15,000</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "   Brand        model    Year   Age   kmDriven Transmission   Owner FuelType  \\\n",
       "0    NaN          NaN  2001.0  23.0  98,000 km          NaN     NaN  Unknown   \n",
       "3    NaN        Swift  2017.0   7.0        NaN       Manual  second  Unknown   \n",
       "11   NaN          NaN     NaN   3.0  25,000 km    Automatic     NaN      NaN   \n",
       "25   NaN       Hector  9999.0   5.0  32,618 km          NaN     NaN   Petrol   \n",
       "26   NaN  Swift-Dzire     NaN   NaN  70,000 km       Manual     NaN   Diesel   \n",
       "\n",
       "   PostedDate                                       AdditionInfo     AskPrice  \n",
       "0      Nov-24  Honda City v teck in mint condition, valid gen...   ₹ 1,95,000  \n",
       "3         NaN     Maruti Suzuki Swift 2017 Diesel Good Condition   ₹ 5,65,000  \n",
       "11     Nov-24           Kia Carnival Premium 8 STR, 2021, Diesel  ₹ 29,00,000  \n",
       "25     Oct-24                            MG Hector, 2019, Petrol  ₹ 12,50,000  \n",
       "26     Nov-24   Maruti Suzuki Swift Dzire Vdi BSIV, 2012, Diesel   ₹ 3,15,000  "
      ]
     },
     "execution_count": 6,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "used_cars_dataset[used_cars_dataset[\"Brand\"].isnull()].head()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "2b689d5d-1f1e-40c6-bae7-1e7e93b51a22",
   "metadata": {},
   "source": [
    "# Handling Numerical Columns\n",
    "\n",
    "- Year \n",
    "- Age\n",
    "\n",
    "## Replacing missing values with the median because it is less affected by unusually old and new cars than the mean."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "5dc2338c-f6e1-4553-9cee-77ff5b8325d3",
   "metadata": {},
   "outputs": [],
   "source": [
    "used_cars_dataset[\"Year\"] = used_cars_dataset[\"Year\"].fillna(used_cars_dataset[\"Year\"].median())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "bb63d8eb-2dd8-4a13-94c8-e742f0c87bf6",
   "metadata": {},
   "outputs": [],
   "source": [
    "used_cars_dataset[\"Age\"] = used_cars_dataset[\"Age\"].fillna(used_cars_dataset[\"Age\"].median())"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "95383e77-b933-4411-aa72-87beb9784b56",
   "metadata": {},
   "source": [
    "# Handling Categorical Columns\n",
    "\n",
    "- Brand\n",
    "- Model\n",
    "- Transmission\n",
    "- Owner\n",
    "- Fuel Type\n",
    "\n",
    "## Missing Value Imputation\n",
    "\n",
    "For categorical (text) data, missing values are imputed using the **mode**.  \n",
    "The mode represents the most frequent category in the dataset, making it a reliable and widely adopted preprocessing technique for handling missing categorical values.\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "52a48a36-151f-4dd6-8581-df28acf0ce5a",
   "metadata": {},
   "outputs": [],
   "source": [
    "categorical_columns = [\n",
    "    \"Brand\",\n",
    "    \"model\",\n",
    "    \"Transmission\",\n",
    "    \"Owner\",\n",
    "    \"FuelType\"\n",
    "]\n",
    "\n",
    "for column in categorical_columns:\n",
    "    used_cars_dataset[column] = used_cars_dataset[column].fillna(\n",
    "        used_cars_dataset[column].mode()[0]\n",
    "    )"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "30fd49bc-3b67-44f5-afd4-20973b2b3e4f",
   "metadata": {},
   "source": [
    "# Handling PostedDate\n",
    "\n",
    "- Impute missing values with the mode (most common date) to avoid gaps in temporal features.\n",
    "- Converting the column to datetime type to ensure consistency and enable time-based feature engineering.\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "f5c855c0-2256-43d6-afce-0766ea2b2bf0",
   "metadata": {},
   "outputs": [],
   "source": [
    "used_cars_dataset[\"PostedDate\"] = used_cars_dataset[\"PostedDate\"].fillna(\n",
    "    used_cars_dataset[\"PostedDate\"].mode()[0]\n",
    ")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "485f95af-b479-457a-863f-2f5759ce2280",
   "metadata": {},
   "outputs": [],
   "source": [
    "used_cars_dataset[\"PostedDate\"] = pd.to_datetime(\n",
    "    used_cars_dataset[\"PostedDate\"], \n",
    "    format='%b-%y', \n",
    "    errors='coerce'\n",
    ")    "
   ]
  },
  {
   "cell_type": "markdown",
   "id": "977be0a7-5367-443b-8c92-eeb90f7ecb6e",
   "metadata": {},
   "source": [
    "# Verifying that there are no missing values"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "61e1d02c-b67d-41a7-830b-da7edd6f265a",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "0",
         "rawType": "int64",
         "type": "integer"
        }
       ],
       "ref": "bbd5a959-d51b-49ad-9a73-19162c4ef9e3",
       "rows": [
        [
         "Brand",
         "0"
        ],
        [
         "model",
         "0"
        ],
        [
         "Year",
         "0"
        ],
        [
         "Age",
         "0"
        ],
        [
         "kmDriven",
         "6231"
        ],
        [
         "Transmission",
         "0"
        ],
        [
         "Owner",
         "0"
        ],
        [
         "FuelType",
         "0"
        ],
        [
         "PostedDate",
         "0"
        ],
        [
         "AdditionInfo",
         "0"
        ],
        [
         "AskPrice",
         "0"
        ]
       ],
       "shape": {
        "columns": 1,
        "rows": 11
       }
      },
      "text/plain": [
       "Brand              0\n",
       "model              0\n",
       "Year               0\n",
       "Age                0\n",
       "kmDriven        6231\n",
       "Transmission       0\n",
       "Owner              0\n",
       "FuelType           0\n",
       "PostedDate         0\n",
       "AdditionInfo       0\n",
       "AskPrice           0\n",
       "dtype: int64"
      ]
     },
     "execution_count": 12,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "used_cars_dataset.isnull().sum()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "7147fed9-aa63-42da-b285-e3f81e20a3be",
   "metadata": {},
   "source": [
    "- KmDriven still has missing value so we gonna handle that and clean the etxt and convert it to numbers before filling missing value."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "ffee3301-89f9-4016-b5b9-cea23eeb05c0",
   "metadata": {},
   "outputs": [],
   "source": [
    "used_cars_dataset[\"kmDriven\"] = (\n",
    "    used_cars_dataset[\"kmDriven\"]\n",
    "    .str.replace(\",\", \"\", regex=False)\n",
    "    .str.replace(\" km\", \"\", regex=False)\n",
    ")\n",
    "\n",
    "used_cars_dataset[\"kmDriven\"] = pd.to_numeric(\n",
    "    used_cars_dataset[\"kmDriven\"],\n",
    "    errors=\"coerce\"\n",
    ")\n",
    "\n",
    "used_cars_dataset[\"kmDriven\"] = used_cars_dataset[\"kmDriven\"].fillna(\n",
    "    used_cars_dataset[\"kmDriven\"].median()\n",
    ")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "d11975a9-5c72-4d45-bb09-4dd52648cef9",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "0",
         "rawType": "int64",
         "type": "integer"
        }
       ],
       "ref": "443d2fb8-80b7-4fcd-a2ea-f083727cb3c0",
       "rows": [
        [
         "Brand",
         "0"
        ],
        [
         "model",
         "0"
        ],
        [
         "Year",
         "0"
        ],
        [
         "Age",
         "0"
        ],
        [
         "kmDriven",
         "0"
        ],
        [
         "Transmission",
         "0"
        ],
        [
         "Owner",
         "0"
        ],
        [
         "FuelType",
         "0"
        ],
        [
         "PostedDate",
         "0"
        ],
        [
         "AdditionInfo",
         "0"
        ],
        [
         "AskPrice",
         "0"
        ]
       ],
       "shape": {
        "columns": 1,
        "rows": 11
       }
      },
      "text/plain": [
       "Brand           0\n",
       "model           0\n",
       "Year            0\n",
       "Age             0\n",
       "kmDriven        0\n",
       "Transmission    0\n",
       "Owner           0\n",
       "FuelType        0\n",
       "PostedDate      0\n",
       "AdditionInfo    0\n",
       "AskPrice        0\n",
       "dtype: int64"
      ]
     },
     "execution_count": 14,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "used_cars_dataset.isnull().sum()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "0e30dce4-b56c-48d4-8116-8e87313cb7b6",
   "metadata": {},
   "source": [
    "# 3. Cleaning and preprocessing data "
   ]
  },
  {
   "cell_type": "markdown",
   "id": "06dd12d4-2fdf-42f9-9f0c-33a5c1307def",
   "metadata": {},
   "source": [
    "## We are going to start by removing duplicate records for the following reasons:\n",
    "\n",
    "- Duplicate records can bias the machine learning model by giving extra weight to repeated observations.\n",
    "- Removing duplicates ensures that each car listing is unique and improves the quality of the dataset."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "f805ef3b-90c8-46f0-b5e7-042004050c23",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "np.int64(9653)"
      ]
     },
     "execution_count": 15,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "used_cars_dataset.duplicated().sum() #Checking for duplicate rows\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "349f3058-9c42-4154-894f-c980a5d38125",
   "metadata": {},
   "outputs": [],
   "source": [
    "used_cars_dataset.drop_duplicates(inplace=True)  # Removing duplicate rows"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "9b037334-bbdc-47d4-b3f0-d718b8f87e83",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "np.int64(0)"
      ]
     },
     "execution_count": 17,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "used_cars_dataset.duplicated().sum() # Verifying that duplicates have been removed"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "941c57d4-41b0-49df-8df7-7a9fda04633c",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "0",
         "rawType": "int64",
         "type": "integer"
        }
       ],
       "ref": "a0bae52d-96c5-4281-ae0b-ce370f6d4de6",
       "rows": [
        [
         "Brand",
         "0"
        ],
        [
         "model",
         "0"
        ],
        [
         "Year",
         "0"
        ],
        [
         "Age",
         "0"
        ],
        [
         "kmDriven",
         "0"
        ],
        [
         "Transmission",
         "0"
        ],
        [
         "Owner",
         "0"
        ],
        [
         "FuelType",
         "0"
        ],
        [
         "PostedDate",
         "0"
        ],
        [
         "AdditionInfo",
         "0"
        ],
        [
         "AskPrice",
         "0"
        ]
       ],
       "shape": {
        "columns": 1,
        "rows": 11
       }
      },
      "text/plain": [
       "Brand           0\n",
       "model           0\n",
       "Year            0\n",
       "Age             0\n",
       "kmDriven        0\n",
       "Transmission    0\n",
       "Owner           0\n",
       "FuelType        0\n",
       "PostedDate      0\n",
       "AdditionInfo    0\n",
       "AskPrice        0\n",
       "dtype: int64"
      ]
     },
     "execution_count": 18,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "used_cars_dataset.isnull().sum()\n",
    "\n",
    "# This is just to confirm that missing values were successfully handled during preprocessing."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "bb6335a1-07f6-48e1-a8a0-0dc6b5227232",
   "metadata": {},
   "source": [
    "# Checking if Askprice column is Numeric or an object (string)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "4e843778-e31e-4159-9130-7bc82c1f3def",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "AskPrice",
         "rawType": "str",
         "type": "string"
        }
       ],
       "ref": "118c12a5-c414-4e16-be3d-85411002d796",
       "rows": [
        [
         "0",
         "₹ 1,95,000"
        ],
        [
         "1",
         "₹ 3,75,000"
        ],
        [
         "2",
         "₹ 1,84,999"
        ],
        [
         "3",
         "₹ 5,65,000"
        ],
        [
         "4",
         "₹ 6,85,000"
        ]
       ],
       "shape": {
        "columns": 1,
        "rows": 5
       }
      },
      "text/plain": [
       "0    ₹ 1,95,000\n",
       "1    ₹ 3,75,000\n",
       "2    ₹ 1,84,999\n",
       "3    ₹ 5,65,000\n",
       "4    ₹ 6,85,000\n",
       "Name: AskPrice, dtype: str"
      ]
     },
     "execution_count": 19,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "used_cars_dataset[\"AskPrice\"].head()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "d68d7612-6e24-41ac-a0cd-060f4f61fcae",
   "metadata": {},
   "source": [
    "# DOCUMENTATION\n",
    "\n",
    "The AskPrice column contains the selling price of each vehicle. During inspection, the values were stored as text because they included the Indian Rupee symbol (₹) and commas used as thousand separators. These characters were removed before converting the column to a numeric data type so it can be used as the target variable in the machine learning model."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "51e970c1-35f3-49e9-bf78-f541e90a0a84",
   "metadata": {},
   "source": [
    "# Cleaning AskPrice's column"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "e39a33ff-6b6f-4b16-8096-3a318d00f471",
   "metadata": {},
   "outputs": [],
   "source": [
    "# Remove the currency symbol and commas\n",
    "used_cars_dataset[\"AskPrice\"] = (\n",
    "    used_cars_dataset[\"AskPrice\"]\n",
    "    .str.replace(\"₹\", \"\", regex=False)\n",
    "    .str.replace(\",\", \"\", regex=False)\n",
    "    .str.strip()\n",
    ")\n",
    "\n",
    "# Convert the column to numeric\n",
    "used_cars_dataset[\"AskPrice\"] = pd.to_numeric(\n",
    "    used_cars_dataset[\"AskPrice\"],\n",
    "    errors=\"coerce\"\n",
    ")"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "809a2bf9-74ca-45ad-acee-53ed6443a212",
   "metadata": {},
   "source": [
    "# Verifying the conversion"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "aaaa627f-5db4-4f19-b829-61e05813e61b",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "dtype('int64')"
      ]
     },
     "execution_count": 21,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "used_cars_dataset[\"AskPrice\"].dtype"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "31fe9314-323e-499c-bbdb-04e6ed605762",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "AskPrice",
         "rawType": "int64",
         "type": "integer"
        }
       ],
       "ref": "bca56ce6-3686-42e6-b020-9b5cd173b688",
       "rows": [
        [
         "0",
         "195000"
        ],
        [
         "1",
         "375000"
        ],
        [
         "2",
         "184999"
        ],
        [
         "3",
         "565000"
        ],
        [
         "4",
         "685000"
        ]
       ],
       "shape": {
        "columns": 1,
        "rows": 5
       }
      },
      "text/plain": [
       "0    195000\n",
       "1    375000\n",
       "2    184999\n",
       "3    565000\n",
       "4    685000\n",
       "Name: AskPrice, dtype: int64"
      ]
     },
     "execution_count": 22,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "used_cars_dataset[\"AskPrice\"].head()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "f2390280-832b-4322-bfb9-ff9878faa12d",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "kmDriven",
         "rawType": "float64",
         "type": "float"
        }
       ],
       "ref": "7bcef294-99d0-4bec-b762-d53668b5c0a0",
       "rows": [
        [
         "0",
         "98000.0"
        ],
        [
         "1",
         "190000.0"
        ],
        [
         "2",
         "65200.0"
        ],
        [
         "3",
         "65200.0"
        ],
        [
         "4",
         "65200.0"
        ]
       ],
       "shape": {
        "columns": 1,
        "rows": 5
       }
      },
      "text/plain": [
       "0     98000.0\n",
       "1    190000.0\n",
       "2     65200.0\n",
       "3     65200.0\n",
       "4     65200.0\n",
       "Name: kmDriven, dtype: float64"
      ]
     },
     "execution_count": 23,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "used_cars_dataset[\"kmDriven\"].head() # The kmDriven does not contain \"km\" so the data is clean."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "cd0819b6-3070-4573-8f59-0550cdffbb62",
   "metadata": {},
   "source": [
    "# Detecting and handling outliers\n",
    "\n",
    "Documentation \n",
    "\n",
    "Boxplots were used to identify potential outliers in the AskPrice and kmDriven variables because they are numerical features that are more likely to contain extreme values. These outliers were reviewed and found to represent realistic vehicle listings rather than data entry errors, so they were retained in the dataset."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "8a453d41-7c13-4c66-97ef-a0f88b7526e7",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "image/png": "iVBORw0KGgoAAAANSUhEUgAAAoQAAAHWCAYAAADuGZguAAAAOnRFWHRTb2Z0d2FyZQBNYXRwbG90bGliIHZlcnNpb24zLjEwLjksIGh0dHBzOi8vbWF0cGxvdGxpYi5vcmcvJkbTWQAAAAlwSFlzAAAPYQAAD2EBqD+naQAAKjZJREFUeJzt3QncXPO9P/BfIiSxJK6EEDu1175dSyOWRomQtlSVWkr1alBVWloEpfSqVm8ttRTXUlFcXC1aBGktte9F7WmjsVQjUbEk8399f/d/5s4zeZ5sN0+e5fd+v16TmTlzzpnfOTOZ5zO/bXrUarVaAgCgWD07ugAAAHQsgRAAoHACIQBA4QRCAIDCCYQAAIUTCAEACicQAgAUTiAEACicQAgAUDiBEOgwPXr0SCeeeGKnegUefPDBtOWWW6ZFFlkkl++xxx6bL89711135ee79tpr2/259t9//7TSSiu1+/MAXYdACN3QpZdemsNF42WppZZK2267bbrllltSV/fMM8/kIPnKK6/M0/1+9NFHaY899kh///vf009+8pN0+eWXpxVXXHGW29188835HA8ePDhNnz49zc/Xtk+fPmn11VdPhx56aJo4cWK7PjfQffXq6AIA7efkk09OK6+8coqfLI+wEGFi5513TjfddFPaZZddunQgPOmkk9LQoUPnaU3Xiy++mF599dV04YUXpoMOOmi2t7vyyitzOSKgjh07Nu2www5pfr22U6dOTX/4wx/Seeedl4PpU089lRZeeOGZbhvH197BFehaBELoxnbaaae0ySab1O8feOCBadCgQemqq67q0oGwvbzxxhv5evHFF5/tbd5777104403ptNOOy1dcsklORzOj0DY+NpGeB0wYED68Y9/nMuy1157tVnWaApfcMEF2718QNeiyRgKEkGnb9++qVevXjMEhW9961tp+eWXT717905rrLFG+tGPfpRrFsP777+f1lxzzXyJ25VoWl1mmWVyn7tp06bV+6ctuuii6aWXXko77rhjDiDRlBo1WtX+ZubRRx/NYadfv355P9tvv326//77649HLWc064ZoAq+aTqMP3sxEzd2nPvWpXJ44D7vttlv605/+VH88yr3NNtvk27H/2GfUQM7K9ddfn89JbPPFL34x/dd//VeutWt22223pa233jo/dxxXnOPvfve7M933Bx98kIN7//7907333jvTdbfbbrt8/fLLL9ePJ54naj2jVnixxRZLe++9d/2x5prVqDH86U9/mtZdd93cDL3kkkumz3zmM+mhhx5qsd4VV1yRNt544/w+WmKJJfIxjx8/fpbnCejcBELoxiZNmpTeeuut9Oabb6ann346HXLIIWnKlClpn332qa8TIW3XXXfNfeYiAEQtU4SVo48+Oh155JF5nfjj/5//+Z/phRdeSN/73vfq244aNSo/R4S0BRZYoL48wmHsK2oj//3f/z0HiNGjR+fLzEQZI7Q9/vjj6dvf/nY6/vjjc8CJYPbHP/4xrzNkyJB0+OGH59sRqKKfX1zWWmutNvd7++2353AaNYDR9zCOKwLWVlttVe+H+LWvfa0e0GL/sc/GY21L1AhGMF166aVzOJo8eXJukm8+rgh2EfAiGJ955pn5nN9zzz1t7jdC5ogRI3I5o/wRumcmgl+ImsLKxx9/nI87+o9GwP/85z/f5vZRe3zEEUfkLwU//OEP0zHHHJODYWMYP/XUU9O+++6bVltttfw+ifXvuOOO/Jr84x//mOW5AjqxGtDtXHLJJVEVN8Old+/etUsvvbTFujfccEN+7JRTTmmxfPfdd6/16NGj9sILL9SXHXvssbWePXvWxo0bV7vmmmvydmeddVaL7fbbb7+8/LDDDqsvmz59em348OG1hRZaqPbmm2/Wl8d6o0ePrt8fOXJkXufFF1+sL5swYUJtscUWqw0ZMqS+rHruO++8c7bOxwYbbFBbaqmlam+//XZ92eOPP56PZd99960vi/3FfmP/s2PixIm1Xr161S688ML6si233LK22267tVjvJz/5Sd5v47E3a3zuyZMn17bZZpvawIEDa48++mirr+3tt9+e9zd+/PjamDFjagMGDKj17du39pe//KXF63DMMcfM8Fzx2Iorrli/P3bs2Lzu4YcfPsO68dqFV155pbbAAgvUTj311BaPP/nkk/kcNC8HuhY1hNCNnXPOObmpMi7R1Bc1WdHfLJo1KzEQIWr3qlq3SjQhR2ZrHJUctWvrrLNO2m+//dLXv/713MTavF0lRr1Wovk17n/44Ye5tqs1Uav4u9/9Lo0cOTKtssoq9eXRJP2lL30pD5x499135/gcvP7663nqmGgmjSbOynrrrZc+/elP5+OfW2PGjEk9e/ZsUfMW/ffinL3zzjv1ZVWfxOjfN6vBHFHjOmzYsPTss8/mZvANNtig1fWin2I060aNXtRMRvNwNF8vu+yyLdaLWuFZue666/Jr1FoNbiwP8Z6Jsn/hC1/Itc7VJWpGo8bwzjvvnOXzAJ2XQSXQjW222WYtBpVEWNlwww1zOIsmzIUWWiiPqo0+ftHHrFHVBBuPV2L9iy++OG266aa5OTEGUVSBoVGEpMZQF2JqlNDWVDHRrP3Pf/4zN1c3i7JEGIm+ahFI50RV/rb2+9vf/rY+2GJORciOc/z222/nS4jzG8H3mmuuSQcffHBetueee6aLLrooh/Foio1+kZ/73OfS7rvvns9Vo2iGjT6I0ZdyZscaYT/OafQHjab5OL7mfcVjyy233CyPI5qb4z3QGJib/fnPf85fECL8tcZAFejaBEIoSASGqCWMwQPxB35Ow1WIABUitMQ+YuqTEsWxxyTWobWQFH0Lq0AYfTDHjRuXa9F+85vfpFtvvTVdffXVeSBI1Io29r+MwS5R83j66aenyy67bIaQ11bYb00MEGpr+zkVgTzCf9R+Npa3EjWUQNclEEJhYqBBiMElISZejmbcGAzRWEsYTZbV45UnnngiD4o44IADcjNs1Hg9+eSTeRRsc3iIUcZVrWB4/vnn83Vb8wZG82fMn/fcc8/N8FiUJYJNNI+G1mol21KVv639Dhw4cK5qByPwRa1YDD5pDkjRvP0f//Ef6bXXXksrrLBCXhblj5rBuMSAjB/84Ad50EqExMZpaqLJPJqMo4k7Xo+YX7C9rbrqqjnox6jxtmoJY52oIYwvAI2vK9A96EMIBYlf4ogaqWj6rZqEY0qS6L939tlnt1g3Rh1H8IopYKptI6RE02LUMMbI4pjs+pvf/Garz9W4vwgScT8CVASi1kSoiiAU/ewam5XjOX75y1/mKVtiKppQBbjZGdkafRCjH16Mkm5cPyZwjnMRxz83IhDGiOhoDo6m38ZLjNAOMd9jiKDVrOobGCOPm8VI3giUP//5z9N3vvOd1N6iD2S8RjHZd7NqqqBo4o7XKNZpnj4o7ldN5kDXpIYQurFo3qtq+mLKlQhW0dQZ/diqcBVTm0QzctRWRRBbf/31c1CKYBb92aJmKJxyyim5VjCmGYmaqxiUccIJJ6Tjjjsuh6DGYBX9C6NZNAafbL755rkc0VQa07pETWBb4jmq+fpi0Er0gTv//PNzaIrpaxrDVISTmB4lBmFE02g0v8b0Kq0544wzcrDdYost8vQqMaXLz372s1yzOTe/pRxT4MQUPI0DZxrFwI6NNtooh8YIdFGrGk3Gw4cPzzWW8Vqce+65uX9fHGtrYt8xiCZelyjnrOYs/L+I1//LX/5yDqHx/ogpg6KW9/e//31+LMoS74N4fY499tj8PomazHgfxLRAMZglmsePOuqodisj0M46epgzMH+mnenTp0+efuW8886rTyVSiWlOvvnNb9YGDx5cW3DBBWurrbZa7Ywzzqiv9/DDD+epRRqnkgkff/xxbdNNN83bvfPOO/UpTRZZZJE8dcywYcNqCy+8cG3QoEF5eplp06a12L552pnwyCOP1Hbcccfaoosumrfddttta/fee+8MxxhTvayyyip5KpTZmYImpmnZaqut8tQs/fr1q40YMaL2zDPPtFhndqedifMQ6zVOj9PsxBNPzOvE9DZ33HFHnoomzlNMqxPXe+21V+3555+f5XN/+9vfzsvPPvvsFq/tgw8+ONMyVq9DW481TjtTvZbxmq+55pq5jEsuuWRtp512yq99o+uuu6629dZb533HJdYfNWpU7bnnnptpeYDOrUf8096hEyhHNCtfe+219T6KAHR++hACABROIAQAKJxACABQOH0IAQAKp4YQAKBwAiEAQOHmemLqmLR0woQJeWLSOfkZKQAA5o+YXTB+mjR+ZWpmv20+14EwwmD1u6IAAHRe48ePz7+ONM8DYdQMVk9Q/QQWAACdR/wEZlTgVbltngfCqpk4wqBACADQec2qe59BJQAAhRMIAQAKJxACABROIAQAKJxACABQOIEQAKBwAiEAQOEEQgCAwgmEAACFEwgBAAonEAIAFE4gBAAonEAIAFA4gRAAoHACIQBA4QRCAIDCCYQAAIUTCAEACicQAgAUTiAEACicQAgAUDiBEACgcAIhAEDhBEIAgMIJhAAAhRMIAQAKJxACABROIAQAKJxACABQOIEQAKBwAiEAQOEEQgCAwgmEAACFEwgBAArXK3VhEydOTJMmTZrpOv3790+DBg2ab2UCAOhqenXlMLjPl/dNH334wUzXW3Ch3umKyy8TCgEAulsgjJrBCIPvr7JNSrVa6vvyuPT+ykPS9L6L19fpOXVSSi/dnddVSwgA0M0CYWV6n/7/e7vv4mn6IgM7tDwAAF2NQSUAAIUTCAEACicQAgAUTiAEACicQAgAUDiBEACgcAIhAEDhBEIAgMIJhAAAhRMIAQAKJxACABROIAQAKJxACABQOIEQAKBwAiEAQOEEQgCAwgmEAACFEwgBAAonEAIAFE4gBAAonEAIAFA4gRAAoHACIQBA4QRCAIDCCYQAAIUTCAEACicQAgAUTiAEACicQAgAUDiBEACgcAIhAEDhBEIAgMIJhAAAhRMIAQAKJxACABROIAQAKJxACABQOIEQAKBwAiEAQOEEQgCAwgmEAACFEwgBAAonEAIAFE4gBAAonEAIAFA4gRAAoHACIQBA4QRCAIDCCYQAAIUTCAEACicQAgAUTiAEACicQAgAUDiBEACgcAIhAEDhBEIAgMIJhAAAhRMIAQAKJxACABROIAQAKJxACABQOIEQAKBwAiEAQOEEQgCAwgmEAACFEwgBAAonEAIAFE4gBAAonEAIAFA4gRAAoHACIQBA4QRCAIDCCYQAAIXrMoFw6tSp6fnnn8/X3em5AAA6WpcJhK+99lo6+OCD83V3ei4AgI7WZQIhAADtQyAEACicQAgAUDiBEACgcAIhAEDhBEIAgMIJhAAAhRMIAQAKJxACABROIAQAKJxACABQOIEQAKBwAiEAQOEEQgCAwgmEAACFEwgBAAonEAIAFE4gBAAonEAIAFA4gRAAoHACIQBA4QRCAIDCCYQAAIUTCAEACicQAgAUTiAEACicQAgAUDiBEACgcAIhAEDhBEIAgMIJhAAAhRMIAQAKJxACABROIAQAKJxACABQOIEQAKBwAiEAQOEEQgCAwgmEAACFEwgBAAonEAIAFE4gBAAonEAIAFA4gRAAoHACIQBA4QRCAIDCCYQAAIUTCAEACicQAgAUTiAEACicQAgAUDiBEACgcAIhAEDhBEIAgMIJhAAAhRMIAQAKJxACABROIAQAKJxACABQOIEQAKBwAiEAQOEEQgCAwgmEAACFEwgBAAonEAIAFE4gBAAonEAIAFA4gRAAoHACIQBA4QRCAIDCCYQAAIXr1dEF6Gx+97vfpR/84Af59sEHH5y6m549e6bp06fn2wsuuGBaaKGF0j//+c9Uq9VaXb9Pnz7pww8/TD169Mi3V1xxxfTMM8/kx2LZTjvtlP72t7/lfbz++utp0qRJ9W1XWmmlvO0//vGP/LzV/v7lX/4lbbTRRmmxxRZLDz30UHr55ZdzWf71X/81jRo1KvXt2zevO2HChPTVr341vffee2mBBRZIK6ywQn6u2GeUO+6vttpqqVevXmmttdZKSy21VFpnnXXS008/nf7+97+n3r17p6uuuipNnDgxTZs2LS2//PLp3Xffzc+/8MILp6233jotvfTSabnllktHH310evvtt/Njq666anrggQfSxx9/nAYOHJgvU6dOTWussUY65JBD6uWLclx//fXp8ccfT2+99VZeb+21187lfuKJJ3K5hg0blj772c+mZ599Npdp8cUXz+c/Hg/rrbdePjdxjuKxELeXWGKJ/Fgc9/vvv5/OP//89Je//CWX9Wtf+1ouQxzTY489li9hgw02yJfYpi2xTTx3lKXxOarl8RzXXXddPueDBg1Kp556aurfv/9M9/fII4/k/zdRznXXXTcfb7w+MxPn7sYbb8znavDgwWm33Xab5TbzU1vnqTOWr3rfxO3qfRTvxTkpc2vHG+bFOehs57Kzlae9dOfj7MrHNq0Tl71Hra0kMAvxhzX+UEQA6NevX2pvzz//fA5oF1xwQVp99dXr999be9f8+CLP/He+PX2RgfVter73Vl5ebTMrQ4cObddjYPZstdVWOZB99NFHc3zKqnDT3uWLcPmrX/2qHq7bQ4TV+OMeYbLZmmuumcNxBIBGsf6RRx6ZhgwZMsM248aNS+eee27ervE54n1/1113tVjeaNlll01XXnllq/v74Q9/mMNjowi4X/jCF9K//du/tbq/n//85+maa65p8TrF67bHHnu0uc381NZ5+vrXv97qee0M5WvN7Ja5tf01fjmZ0/115nPZ2crTXrrzcXblYxvXQWWf3bymyfj/EwY7VuOb9J577pnjMFjVQEatXHupvsVF+caMGVMPg4suumiukWkW/9FbEzWjrd2OGs+oYQtRM/rBBx/kMBjP+6UvfSldccUV+Trux/L4Yx3rn3nmmenHP/5xvh3LTjjhhPzB0yjujx49Oq2yyirpnHPOSTfffHO+jg+JOJao4axELWfUtFb++te/pr333nuG/cXzRBiMYzj88MPTaaedlmtX47zEPiP4NYtl8Vi83kcddVSujYzruN/WNvNTW+cp7sfy5vPakeWL90j1vqnsuuuuafPNN8+347WdVZlbO97Yb7yP4hK35/YcdLZz2dnK016683F25WMb1wXKroaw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E/n2xhtvnGuGfvrTn+YBBZQlup7FQNToP1iJ1sf4rIjxCR988EHOGqXr2dn/Q8d/5DvuuKNFk1Dc1xcECDEuLsJgNAmOHTs2rbzyyk4MM4i/HfGHn/Jsv/32uQtB1BhXl0022STtvffe+bYw2AVqCENMORNV/fHibbbZZnlEUHQOPuCAAzq6aHTgSLEXXnihfv/ll1/O/6ljEMEKK6zgdSmwmfiXv/xluvHGG/NchH/729/y8v79+6e+fft2dPHoAMcee2zaaaed8ufB5MmT8/vjrrvuSr/97W+9HgWKz4XmPsWLLLJIGjBggL7GXSkQ7rnnnnkaiRNOOCF/0Mcw8VtvvXWGgSaUI+YV23bbbVt8aQjxxeHSSy/twJLRUZMQh6FDh7ZYfskll6T999/fi1KgaB7cd9990+uvv56/GMSccxEGP/3pT3d00aDT6vTzEAIAUHAfQgAA2p9ACABQOIEQAKBwAiEAQOEEQgCAwgmEAACFEwgBAAonEAIAdJD4TeURI0akwYMHpx49eqQbbrhhjrY/8cQT83bNl/g1ljkhEALd1iuvvJI/GOOnDbvCfoHyvPfee2n99ddP55xzzlxtf9RRR+Vf5Wm8rL322mmPPfaYo/0IhECXcN999+UfoR8+fPg83e9KK63U4hv1RhttlK655pqZbrP88svnD93m30cFmFPxu9unnHJK+uxnP9vq4x988EEOfcsuu2z+jNp8883zb3NXFl100bT00kvXLxMnTkzPPPNMOvDAA+eoHAIh0CX84he/SIcddlhuXpkwYcI83ffJJ5+cA96jjz6aNt100/wb6vfee2+r63744Yc5mMYHb69enf7n4IEu7tBDD81fiMeMGZOeeOKJXPP3mc98Jv35z39udf2LLroorb766ulTn/rUHD2PQAh0elOmTElXX311OuSQQ3IN4aWXXlp/7J133kl77713WnLJJVPfvn3Taqutli655JJW9zNt2rT0la98Ja255prptddeqy9fbLHFcsCLD9Foton93HTTTfUaxO9///tp3333Tf369UsHH3xwq03GTz/9dNpll13yOrG/+DB+8cUXW3xIr7XWWqlPnz75+c8999x2OltAd/Haa6/lz7NotYjPlFVXXTXXFm699datfs5NnTo1XXnllXNcOxh8vQU6vV/96lc5RK2xxhppn332SUcccUQ69thjcyg7/vjjc/PILbfckgYOHJheeOGF9P7777fa7LLXXnvlMPf73/8+B8jWRK3fggsumGsCKz/60Y/SCSeckEaPHt3qNn/961/TkCFD0tChQ9PYsWNzKLznnnvSxx9/nB+PD+jY/uyzz04bbrhhron86le/mpt/9ttvv3l2noDu5cknn8xfZOPLavPn2YABA2ZY//rrr0+TJ0+eq88VgRDoEs3FEQRDNJVMmjQp3X333TmAxTfoCFmbbLJJvUavtRrGqFmMD9E777wz9e/fv9XniRB45pln5v1vt9129eVx+1vf+lb9foTKRlGrGPuMJp0Ik6HxAzyCZOz3c5/7XL6/8sor5xB7/vnnC4RAm+KzK7qoPPzww/m6UfQdbBYtEdFSMWjQoDSnBEKgU3vuuefSAw88kL/5VjV40ccvQmIEwmhG/vznP58eeeSRNGzYsDRy5Mi05ZZbtthH1Awut9xyufYumoObfec730nHHXdcbm6JD9nTTz+9xeCVKmy2JZqOozmnCoPNIwij6TiacKJWsBK1h20FU4AQX3ajhvCNN96YZZ/Al19+OX/h/e///u80NwRCoFOL4BfhKeboqtRqtdS7d+/cBBsj9F599dV08803p9tuuy1tv/32adSoUbmZt7LzzjunK664InfMbqz5qxx99NFp//33z2EwvllHU3SjWc3n1VrIbPyGHy688MI8OrBR8zd+oDxTpkzJXV0ag118yVxiiSVyS0P0kY4+zNHKEAHxzTffTHfccUdab731Wnxxvfjii9MyyyyTPxPnhkElQKcVQfCyyy7LH4TxAVldHn/88RwQr7rqqrxe9AeMPjMR+s4666x0wQUXtNhP1CJGrd+uu+6am5qbRd/DT3ziE3lgSXMYnB3xwRz9Ej/66KMZHouAGWV96aWX8nM0XqLpGCjbQw89lINeXMKRRx6Zb0e/4xCDRyIQRreV6EcdrSAPPvhgWmGFFer7mD59eh5sF19s5/aLphpCoNP69a9/nUcRR3Nrc/NqNBNH7WFMQbPxxhunddZZJ/cRjG1iNG+zmLImml6if00MQIlRevNyWoif/exn6Ytf/GIe7BJlvf/++9Nmm22WP8BPOumkdPjhh+fl0Qcyyhl/BOLY4sMfKNfQoUNzq0dboitKfIbEpS09e/ZM48eP/z+VQw0h0GlF4Nthhx1a7WsXgTBCVfQpjBAWtXQx0je+HcfgjtbE6OT4UI0m5LbmGZwbMdov+idG088222yTA2o0EVd9Cg866KDc2Tu+6a+77rp5nfg2r4YQ6Cx61GYWSwEA6PbUEAIAFE4gBAAonEAIAFA4gRAAoHACIQBA4QRCAIDCCYQAAIUTCAEACicQAgAUTiAEACicQAgAkMr2/wChkUWZ5SQ6rAAAAABJRU5ErkJggg==",
      "text/plain": [
       "<Figure size 800x500 with 1 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    },
    {
     "data": {
      "image/png": "iVBORw0KGgoAAAANSUhEUgAAAoQAAAHWCAYAAADuGZguAAAAOnRFWHRTb2Z0d2FyZQBNYXRwbG90bGliIHZlcnNpb24zLjEwLjksIGh0dHBzOi8vbWF0cGxvdGxpYi5vcmcvJkbTWQAAAAlwSFlzAAAPYQAAD2EBqD+naQAAMIxJREFUeJzt3QWUJNXdN+C7rCO7QGAXd3cnsHgIbi9BgkPQLJAEDU7wQICQlwDBFxIkQHAIwYO7u7v74izb7/nf79R8PbMzq707cp/nnJ6Zrq6uun2rq/rX996q6Var1WoJAIBiTdTeBQAAoH0JhAAAhRMIAQAKJxACABROIAQAKJxACABQOIEQAKBwAiEAQOEEQgCAwgmEwATRrVu39Ic//KFD1faDDz6Yll122TTJJJPk8j322GOtzjdkyJD8+EMPPZQ6k6jvKDfAqAiE0MlVYaX+NmDAgLTyyiunf//736mze+aZZ3Kwee211xq63B9++CFtvPHG6ZNPPkl//vOf09///vc088wzp/Z0++23N9uOvXv3TgMHDkwrrbRSOvroo9OHH37YruUDuq4e7V0AoDEOP/zwNOuss6b49+Tvv/9+DoprrbVWuuaaa9I666zTqQPhYYcdlkPRLLPM0rDlvvzyy+n1119PZ555Ztphhx1SR/Kb3/wmLbnkkunHH3/MIfCee+5Jhx56aDrxxBPTJZdcklZZZZXRWs5BBx2U9ttvv/FeXqDzEwihi1hzzTXTEkss0XR/++23z61LF110UacOhOPLBx98kH9PPvnkqaNZfvnl00YbbdRs2uOPP55WW2219Itf/CKH5GmnnbbN53/11Ve5G7xHjx75BjAquoyhi4qg07dv3xECQYSFvfbaK80444y5S3LuuedOxx9/fG5ZDN98802aZ5558i3+rkTXaoSQGHMXLVdh2223TZNOOml65ZVX0uqrr55DyHTTTZdbK6vljcyjjz6ag2y/fv3ycn72s5+l++67r+nxaOWMbt0QXeBVV2p0rY7MrbfemkNVlCfqYf3110/PPvts0+NR7hVXXDH/HcuPZUYL5Jj49NNP01JLLZVmmGGG9PzzzzerjzfeeCOH8Ph7+umnT6ecckp+/Mknn8yte1Gu6J6+8MILR3t9Cy+8cDrppJPSZ599lv7617+OME4wQuLmm2+epphiirTccss1e6yywAIL5Hpsafjw4bmc9SE0psX65p9//tSnT5/85WLnnXfOr7tetNrGa73rrrtyfcS8s802Wzr//PPHqD6B9iUQQhfx+eefp48++ih3MT799NPp17/+dfryyy/Tlltu2TRPhLT11lsvj5lbY401chdkBMJ99tkn7bnnnnmeCJHnnXdeeumll9KBBx7Y9Nxdd901ryNCWvfu3ZumRziMZUVgOO6449Liiy+euzfjNjJRxght0fK17777poMPPji9+uqrOZjdf//9eZ4VVlghd5+GAw44II/zi9u8887b5nJvvvnmHE6jBTACUbyu6HIdNGhQ0zjECDaxvBDLj2XWv9ZRiXqOYBdd8//9739zHdbXR4TcCNxRHxGYdtttt1xvUU/RinvsscemySabLG299db5NY+uCGyxfW688cYRHotg+/XXX+exhjvuuGOrz990003THXfckd57771m0yPMvfPOO+mXv/xl07Soo3hfRL395S9/Sdttt1264IILct3G+Mt68V6Jsv385z9PJ5xwQg6lEY5jGwOdRA3o1M4999xoihvh1rt379qQIUOazXvllVfmx4488shm0zfaaKNat27dai+99FLTtP3337820UQT1e64447apZdemp930kknNXveNttsk6fvvvvuTdOGDx9eW3vttWu9evWqffjhh03TY75DDz206f4GG2yQ53n55Zebpr3zzju1ySabrLbCCis0TavWfdttt41WfSyyyCK1AQMG1D7++OOmaY8//nh+LVtvvXXTtFheLDeWP7p1/OCDD9befffd2vzzz1+bbbbZaq+99lqr9XH00Uc3Tfv0009rffv2zfV78cUXN01/7rnnRqiT0SnTwgsvXJtiiima7sfz4zmbbbbZCPNWj1Wef/75fP/kk09uNt/gwYNrk046ae3rr7/O9++888483wUXXNBsvhtuuGGE6TPPPHOeFu+TygcffJDff3vttVebrwPoWLQQQhcR3ZI33XRTvv3jH//IXYNxssTll1/eNM/111+fW/eqVrdKdCFHZqs/Kzla16K7cJtttkmDBw/OXawtn1eJFrBKdFHG/e+//z631rUmWtGilWuDDTbI3YuV6JKObs9osfriiy/GuA7efffdfOmYaJ2acsopm6YvtNBCufUqXv+4eOutt3I9RAtZtLS1dVZy/Ukq0WUdLYjRTbzJJps0TY9p8Vh0t4+J6IYeOnToCNN32WWXUT53rrnmSossskj65z//2WxbXHbZZWndddfNrY/h0ksvTf379891Fq2h1S1af2P9t912W7PlzjfffLm1tzL11FPn1zemrw1oP0YbQxcR47fqTyrZbLPN0qKLLprDWYzx6tWrVz6rNsb4RXdlvaoLNh6vxPznnHNOPts1xoWde+65rV7TbqKJJmoW6qrgEdq6VEx0a0f3Zn1Xa31ZYvzam2++mQPpmKjK39Zy//Of/zSdcDE2ttpqqzwmM8YjTjPNNK3OE3UVgahehKsYa9iy/mJ6yzF5oxLDAFpuvxBnmI+O6DaO7vK33347jxuM8ZjRvR7TKy+++GIeHhCXLxrZCTmVmWaaaYR5ott4TF8b0H60EEIXFUEtWgmj1Sw+4MdGBKjw7bffjvUyupINN9wwn9QRY+raUj++cnSmj87JN5VomXzhhRfSHHPMMcJjVeveqETwi3VGK2CIy9hEMI3xjZUI5BEGqxbnlrc4aajRrw1oX1oIoQsbNmxYU6tSiC7O6MaNLsf6Vqbnnnuu6fHKE088kT/442SC6IaNbtA4SzbCQ70ID9E1WLUKhggtoa3rBkYL2sQTT9x0dm69KEuE2TgpI4zJf9qoyt/Wcqeaaqqxbh0Mu+++ew5jhxxySK6HCX2Nv+jajTO/48SOsRUtidGaHN3G0XocQwqi6z7OOK/MPvvs+X0SJ5SMbtAEOjcthNBFRWtSjNOLrt+qSzguVB1jxuovWxLirOMIXnF2bPXcGIcX3cvRGhZnyMYZtXvssUer66pfXrQKxf2ePXvmy8i0JlqU4pp6V111VbNu5VhHXIolLpsSl6IJVYCLlrlRiTGIMUYuzpKun/+pp57KdRGvf1zF2dB777132n///dNpp52WJpQ4G/t3v/td7oqNM77HRbQSxuV9YkhAjA2s7y4OMdYx3idHHHFEq18yRmdbAJ2LFkLoIuKEkKqlL8Z4RbCKbt5oxarCVZw4EN3IcYmVCGJxbbsIShHMImxEy1A48sgjc6vgLbfcklsS46SMaBWL/3wRlxepD1YxZu6GG27IJ58svfTSuRzXXXddHqfWcixdvVhHdD9G+IuTVmJs3umnn56+++67fLmWSgS8CJBxqZYY1xYtWXHJl7bGt/3pT3/KwXaZZZbJF+eOFrWTTz45t+g16n8pxzqiLBHMon7qL+3TCHfeeWfupo9Q9vHHH6e77747XX311fk1XHHFFW2OXxxdEfgi1MYtTr5ZddVVmz0eJ87EZWeOOeaY/D6I8B4BP95P0dUcXxJaXjgb6OTa+zRnoPGXnenTp0++/Mppp52WLwNTb+jQobU99tijNt1009V69uxZm3POOWt/+tOfmuZ7+OGHaz169Gh2KZkwbNiw2pJLLpmfF5dSqS6zMskkk+RLx6y22mq1iSeeuDZw4MB8uZMff/yx2fNbXmIlPPLII7XVV189X/IknrvyyivX7rnnnhFe45lnnpkv89K9e/fRugTNzTffXBs0aFC+3Eu/fv1q6667bu2ZZ55pNs/YXnamEq8vLvUSdRWX86mvj5ZWXHHFfKmaluKSLXGJnpZlqm6xfaaeeup8GZ6jjjoqX86lrUvL1F/ip+VjrYn6icd22GGHNl/3GWecUVt88cVzPcblgBZccMHavvvumy8P1NZrqH/NcQM6h27xo71DKdA5RbdyjGurxigC0DkZQwgAUDiBEACgcAIhAEDhjCEEACicFkIAgMIJhAAAhRvrC1PHv6t655138kVZx+RfSwEAMGHE1QXj35XGf56Kfwva8EAYYbD6X6MAAHRcb775ZpphhhkaHwijZbBaQfVvsQAA6Di++OKL3IBX5baGB8KqmzjCoEAIANBxjWp4n5NKAAAKJxACABROIAQAKJxACABQOIEQAKBwAiEAQOEEQgCAwgmEAACFEwgBAAonEAIAFE4gBAAonEAIAFA4gRAAoHACIQBA4QRCAIDCCYQAAIUTCAEACicQAgAUTiAEACicQAgAUDiBEACgcAIhAEDhBEIAgMIJhAAAhRMIAQAKJxACABROIAQAKJxACABQOIEQAKBwAiEAQOEEQgCAwgmEAACFEwgBAAonEAIAFK5Hexego3v//ffT559/Pk7L6N+/fxo4cGDDygQA0EgC4SjC4JZbbZ1++P67carknr16p3/8/XyhEADokATCkYiWwQiD38y2Yhrep3+r80z0zWep76t3pG9mXSEN7zv5iI9/+3lKr/w3L0srIQDQEQmEoyHC4PBJphr5PH0nH+U8AAAdkZNKAAAKJxACABROIAQAKJxACABQOIEQAKBwAiEAQOEEQgCAwgmEAACFEwgBAAonEAIAFE4gBAAonEAIAFA4gRAAoHACIQBA4QRCAIDCCYQAAIUTCAEACicQAgAUTiAEACicQAgAUDiBEACgcAIhAEDhBEIAgMIJhAAAhRMIAQAKJxACABROIAQAKJxACABQOIEQAKBwAiEAQOEEQgCAwgmEAACFEwgBAAonEAIAFE4gBAAonEAIAFA4gRAAoHACIQBA4QRCAIDCCYQAAIUTCAEACicQAgAUTiAEACicQAgAUDiBEACgcAIhAEDhBEIAgMIJhAAAhRMIAQAKJxACABROIAQAKJxACABQOIEQAKBwAiEAQOEEQgCAwgmEAACFEwgBAAonEAIAFE4gBAAonEAIAFA4gRAAoHACIQBA4QRCAIDCCYQAAIUTCAEACicQAgAUTiAEACicQAgAUDiBEACgcAIhAEDhBEIAgMIJhAAAhRMIAQAK12kD4bfffpteeOGF/Lt06gIAKDIQvvHGG2mnnXbKv0unLgCAIgMhAACNIRACABROIAQAKJxACABQOIEQAKBwAiEAQOEEQgCAwgmEAACFEwgBAAonEAIAFE4gBAAonEAIAFA4gRAAoHACIQBA4QRCAIDCCYQAAIUTCAEACicQAgAUTiAEACicQAgAUDiBEACgcAIhAEDhBEIAgMIJhAAAhRMIAQAKJxACABROIAQAKJxACABQOIEQAKBwAiEAQOEEQgCAwgmEAACFEwgBAAonEAIAFE4gBAAonEAIAFA4gRAAoHACIQBA4QRCAIDCCYQAAIUTCAEACicQAgAUTiAEACicQAgAUDiBEACgcAIhAEDhBEIAgMIJhAAAhRMIAQAKJxACABROIAQAKJxACABQOIEQAKBwAiEAQOEEQgCAwgmEAACFEwgBAAonEAIAFE4gBAAonEAIAFA4gRAAoHACIQBA4QRCAIDCCYQAAIUTCAEACicQAgAUTiAEACicQAgAUDiBEACgcAIhAEDhBEIAgML1SJ3ASiut1OZjO+20UxoyZEiaZZZZUomee+65tMsuuzTVRWfTr1+/NN988+XfDz/8cPryyy/TxBNPnAYOHJi+++67NMUUU6Snnnoqff/9903P6d27d5p55pnTZJNNlqaffvq0zDLLpGeeeSb9+OOP+fnDhw9PL730Unr77bfTsGHD8nwffPBB0/NXWWWVtM8+++S///a3v6Vnn302r3/DDTdMtVotnXfeeWno0KH5PbXeeuulr7/+Ok0++eR5/s8++yxNOeWUaf75509PPvlkeuyxx/L0RRZZJC244ILp6aefTp988kmadNJJ0913353eeeedNMMMM6Sdd9459e3bt9U6iNd2xRVX5OX16dMnzTHHHOknP/lJXk+I5cV6owxTTTVVXne1nphnoYUWSt27d29aXtTDE088kR9vWe6W844P9euvX2db0xux7EYvo5rno48+yvN98cUXaaKJJsrbOW4jW2dryw+jW+54P1x11VX5vTPddNOl9ddfP/Xq1Wu81smYLru16TGto5S7Ld988006/fTT01tvvdW0X0YZYz9+5JFH8nFiwIABabHFFmu2P4/t+zi25eWXX57uuuuufH/QoEHpF7/4RZv10ta+G8fEa665Jr377ru5bvfff/98jGlNHAOPOeaY9PLLL+fj2nbbbZeWWmqpNsvYiO3QWr22dbxrlCh3bLf6Y/Co9s1x8U2DXmN7vO9HV7dafAKOhThA9u/fP33++ef5TdceYbBet27d0m233dbQdb/wwgs5ZH0133pp+CRTtTrPRF99lCZ55uo256keP+OMM9Jcc83VLnVD40U4iOA5qmn14sPgqKOOajYtAukll1wy0ue1VH0oVaaZZpo0ePDgtMIKK6Q77rgjnXrqqem9995r9bn1844Pra0/1hnv1dtvv32E6WNSlraW3ehljKoO44N6zz33bHWdrT23/oN9VOWO98Oll17abPvG9t54442bvvg1uk4asS0jsHz77bfN3sftVe62HHjggflLWks9evTIXxxbark/j+n7OLblP//5z/wls+Vn1aabbjpCvYzqfdfSPPPMk9dRL5YZjQStvcZDDjlkhDI2Yju0Va+tHe8aJcp94oknNtunRrVvjosDG/Qa2+N9PyZ5rUN3GY9J4ImdbuWVV06lEAYbI1rkNtlkk1Yf69mzZ7P5osWgUn1QbLvttvlWP636MIzWy7DccsvlZcUBJQ4slTiYX3zxxfl50SIaZp111twC2lK0VM4555xNZQmxrFNOOSXNNtts6dBDD83Li99xf8cdd8zzRJnjFh9CMa2aNw5MjRbLrNYf5br++uvz7zgQxeuM3/XTx6QsbS270cuo5omyVmafffbcih11ONNMM+UPofhwbbnO1pYfdR7zxy3+Hlm5q/dDHLD33nvv9K9//Sv/jvsxveWHfyPqpBHbctVVV82t6PE+jvdpe5Z7VB/osR9uvvnm6R//+EfeL0MVBmMb/+Y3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oHACIQBA4QRCAIDCCYQAAIUTCAEACicQAgAUTiAEACicQAgAULgeY/vEWq2Wf3/xxReNLA8AAA1S5bQqtzU8EA4dOjT/nnHGGcd2EQAATACR2/r379/m491qo4qMbRg+fHh655130mSTTZa6deuWJkTCjfD55ptvpn79+o339TH+2JZdh23ZddiWXYdt2XV80YDsEzEvwuB0002XJppoosa3EMZCZ5hhhjShRYUIhF2Dbdl12JZdh23ZddiWXUe/ccw+I2sZrDipBACgcAIhAEDhOk0g7N27dzr00EPzbzo327LrsC27Dtuy67Atu47eEzD7jPVJJQAAdA2dpoUQAIDxQyAEACicQAgAUDiBEACgcB0qEJ5yyilplllmSX369ElLL710euCBB0Y6/6WXXprmmWeePP+CCy6Yrr/++glWVhq3Lc8888y0/PLLpymmmCLfVl111VFuezruflm5+OKL838x2mCDDcZ7GRk/2/Kzzz5Lu+66a5p22mnzWY5zzTWX42wn3ZYnnXRSmnvuuVPfvn3zf77YY4890rfffjvBykvr7rjjjrTuuuvm/yISx8srr7wyjcrtt9+eFltssbxPzjHHHGnIkCGpIWodxMUXX1zr1atX7Zxzzqk9/fTTtR133LE2+eST195///1W57/77rtr3bt3rx133HG1Z555pnbQQQfVevbsWXvyyScneNkZt225+eab10455ZTao48+Wnv22Wdr2267ba1///61t956S9V2sm1ZefXVV2vTTz99bfnll6+tv/76E6y8NG5bfvfdd7UllliittZaa9XuuuuuvE1vv/322mOPPaaaO9m2vOCCC2q9e/fOv2M7/uc//6lNO+20tT322GOCl53mrr/++tqBBx5Yu/zyy+OKL7UrrriiNjKvvPJKbeKJJ67tueeeOfucfPLJOQvdcMMNtXHVYQLhUkstVdt1112b7v/444+16aabrnbMMce0Ov8mm2xSW3vttZtNW3rppWs777zzeC8rjd2WLQ0bNqw22WST1c477zxV3Qm3ZWy/ZZddtnbWWWfVttlmG4Gwk27L0047rTbbbLPVvv/++wlYSsbHtox5V1lllWbTIlAMGjRIhXcgaTQC4b777lubf/75m03bdNNNa6uvvvo4r79DdBl///336eGHH85dhfX/Kznu33vvva0+J6bXzx9WX331Nuen427Llr7++uv0ww8/pCmnnHI8lpTxtS0PP/zwNGDAgLT99tur5E68La+++uq0zDLL5C7jgQMHpgUWWCAdffTR6ccff5yAJacR23LZZZfNz6m6lV955ZXc9b/WWmup4E7m3vGYfXqkDuCjjz7KB5k46NSL+88991yrz3nvvfdanT+m037GZlu29Pvf/z6Pp2j5pqfjb8u77rornX322emxxx6bQKVkfG3LCA233npr2mKLLXJ4eOmll9LgwYPzl7X4zwl0nm25+eab5+ctt9xy0SuYhg0blnbZZZd0wAEHTKBS0yhtZZ8vvvgiffPNN3mM6NjqEC2EUPnjH/+YT0a44oor8mBpOo+hQ4emrbbaKp8kNNVUU7V3cRhHw4cPzy29Z5xxRlp88cXTpptumg488MD0t7/9Td12MnESQrTunnrqqemRRx5Jl19+ebruuuvSEUcc0d5FowPpEC2E8eHRvXv39P777zebHvenmWaaVp8T08dkfjrutqwcf/zxORDefPPNaaGFFhrPJaXR2/Lll19Or732Wj5jrj5UhB49eqTnn38+zT777Cq+k+yXcWZxz5498/Mq8847b26hiG7LXr16jfdy05htefDBB+cvazvssEO+H1fl+Oqrr9JOO+2UQ350OdM5tJV9+vXrN06tg6FDvAviwBLfQG+55ZZmHyRxP8awtCam188fbrrppjbnp+Nuy3Dcccflb6s33HBDWmKJJSZQaWnktoxLQD355JO5u7i6rbfeemnllVfOf8elLug8++WgQYNyN3EV6sMLL7yQg6Iw2Lm2ZYzLbhn6qqD//85loLMYr9mn1oFOo4/T4ocMGZJPpd5pp53yafTvvfdefnyrrbaq7bfffs0uO9OjR4/a8ccfny9Vcuihh7rsTCfdln/84x/zJRQuu+yy2rvvvtt0Gzp0aDu+CsZmW7bkLOPOuy3feOONfLb/brvtVnv++edr1157bW3AgAG1I488sh1fBWOzLePzMbblRRddlC9bcuONN9Zmn332fLUO2tfQoUPzJdfiFpHsxBNPzH+//vrr+fHYjrE9W152Zp999snZJy7Z1uUuOxPiejozzTRTDgdxWv19993X9NiKK66YP1zqXXLJJbW55porzx+nYV933XXtUGrGdVvOPPPMeUdoeYuDGJ1vv6wnEHbubXnPPffky3lF+IhL0Bx11FH5skJ0rm35ww8/1P7whz/kENinT5/ajDPOWBs8eHDt008/bafSU7ntttta/fyrtl/8ju3Z8jmLLLJI3vaxX5577rm1RugWP8a9nREAgM6qQ4whBACg/QiEAACFEwgBAAonEAIAFE4gBAAonEAIAFA4gRAAoHACIQBAO7njjjvy/4CfbrrpUrdu3dKVV145xsuIS0off/zxaa655kq9e/dO008/fTrqqKPGaBkCIdBhrLTSSul3v/td6ki23XbbtMEGG7R3MYAu6quvvkoLL7xwOuWUU8Z6Gb/97W/TWWedlUPhc889l66++uq01FJLjdEyeoz12gE6gfjGXZl44onzt/BBgwal3XffPS2++OKjfP5f/vKX/O0bYHxYc801860t3333XTrwwAPTRRddlD777LO0wAILpGOPPTZ/gQ7PPvtsOu2009JTTz2V5p577jxt1llnHeNyaCEEurxzzz03vfvuu+npp5/O38K//PLLtPTSS6fzzz+/zef8+OOPafjw4al///5p8sknn6DlBajstttu6d57700XX3xxeuKJJ9LGG2+c1lhjjfTiiy/mx6+55po022yzpWuvvTYHwVlmmSXtsMMO6ZNPPkljQiAEOqzrrrsuB7ILLrigqev26KOPTgMHDswh7fDDD0/Dhg1L++yzT5pyyinTDDPMkMNfSzHvNNNMkw+Uq622WrrsssvSFltskQ+0n376aZ5nyJAheb7oaplvvvnyOJw33nijWZfxGWeckVsYIyjWW3/99dOvfvWrpvtXXXVVWmyxxVKfPn3ygfqwww7L5axvtYzunf/5n//JrZZzzjlnXi9AvTgGxTHt0ksvTcsvv3yaffbZ0957752WW265pmPdK6+8kl5//fU8T3zJjWPZww8/nDbaaKM0JgRCoEO68MIL02abbZbDYIS3cOutt6Z33nknD8I+8cQT06GHHprWWWedNMUUU6T7778/7bLLLmnnnXdOb7311iiXv8cee6ShQ4emm266qWna119/nbtiIqxFa+KAAQOaPSe+mX/88cfptttua5oW38JvuOGGpjLeeeedaeutt85jep555pl0+umn5wN0ywHeERI32WST/I1/rbXWys8f02/0QNf25JNP5t6KOFlk0kknbbr997//TS+//HKeJ76gRrdyhMEIjdGVfPbZZ+fj1PPPPz/a6xIIgQ4nunUHDx6cu0Ii8FWiFfB///d/8ziZaJGL3xHiDjjggNzKtv/++6devXqlu+66a5TrmGeeefLv1157rWnaDz/8kE499dS07LLL5mVH6129CJ4x1ifCaiVaG6eaaqq08sorNwW9/fbbL22zzTa5dfDnP/95OuKII3IwrBctjxF455hjjtzqGd3YDzzwwDjUGtDVfPnll6l79+65xe+xxx5rusW4wRjfHKaddtrUo0ePHBor8847b1ML4+hyUgnQoUTA+uCDD9Ldd9+dllxyyWaPzT///Gmiif7/99joOo4B1pU4cP7kJz/Jzx+V6kSR+pNOIkwutNBCI31etOTtuOOOOThGt3K0YP7yl79sKtfjjz+ey17fIhjf8L/99tscXquQWb+eSSaZJPXr12+0yg2UY9FFF83Hjzg2ROtfa+IkuRiSEi2G0aUcXnjhhfx75plnHu11CYRAhzsAPvLII+mcc85JSyyxRLPA1rNnz2bzxmOtTWs5xq818Q275dl4ffv2bba+1sT1wiJMxvjGCKzRRfznP/+52Tf6aCXccMMNR3hujCkc2WsZnXIDXcuXX36ZXnrppab7r776am4FjB6RaPWLL6ExDOWEE07Ix8cPP/ww3XLLLflL5dprr51WXXXVPGY5ek1OOumkfBzZddddc+9EfavhqAiEQIcS33DjwBfjYKLF769//et4WU8cOKNVLg6mYyJCXYS9aBmMg3h0LcfBuBJ/x7id6AoGGJWHHnqoachJ2HPPPfPvGHYS44/j5JEjjzwy7bXXXuntt9/OQ1R++tOfNg2nid6JGF4Tl9JaYYUVco9DDG2J4+iYEAiBDie+1caA6AiFMTYmwtu4iGt3vffee3ngdXSlxHi++G8AMQh7bC4pE9/Y42AcJ55sueWWzR475JBD8mMzzTRTPssvDtbRjRzXCIuDOkC9OM6N7Fqn0ZsQvQ5xa0tc/eBf//pXGhcCIdAhRctbnFVctRSOi+22266pdS/+pVNcsiFO4Khv2RsTq6yySu7OiZbAzTffvNljq6++er4eWFwSJ85YjoN5nMAS1wUD6Ki61VyCHwCgaC47AwBQOIEQAKBwAiEAQOEEQgCAwgmEAACFEwgBAAonEAIAFE4gBAAonEAIAFA4gRAAoHACIQBAKtv/AaLCtvudM1WBAAAAAElFTkSuQmCC",
      "text/plain": [
       "<Figure size 800x500 with 1 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "import matplotlib.pyplot as plt\n",
    "import seaborn as sns\n",
    "\n",
    "# Boxplot for AskPrice\n",
    "plt.figure(figsize=(8,5))\n",
    "sns.boxplot(x=used_cars_dataset[\"AskPrice\"])\n",
    "plt.title(\"Boxplot of AskPrice\")\n",
    "plt.show()\n",
    "\n",
    "# Boxplot for kmDriven\n",
    "plt.figure(figsize=(8,5))\n",
    "sns.boxplot(x=used_cars_dataset[\"kmDriven\"])\n",
    "plt.title(\"Boxplot of kmDriven\")\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "95892d4f-f47c-4867-9082-58905abf60a0",
   "metadata": {},
   "source": [
    "# Converting PostedDate to a Datetime Format\n",
    "\n",
    "-Converting the PostedDate column from a string to a datetime format so that useful information such as the year, month, and day can be extracted for analysis and model training."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "6f544059-d2e9-44d6-9dd6-6d209607faeb",
   "metadata": {},
   "outputs": [],
   "source": [
    "# Converting PostedDate to datetime\n",
    "used_cars_dataset[\"PostedDate\"] = pd.to_datetime(\n",
    "    used_cars_dataset[\"PostedDate\"],\n",
    "    errors=\"coerce\"\n",
    ")"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "0c55714f-2529-493a-91c7-220d9d014acc",
   "metadata": {},
   "source": [
    "# Verification of the Posteddate to a Datetime Format                   "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "3bbe2a42-8be9-4fd5-8dfa-19de1e726e2c",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "PostedDate",
         "rawType": "datetime64[us]",
         "type": "datetime"
        }
       ],
       "ref": "334926a6-a67c-4685-91bc-451b0cf59dba",
       "rows": [
        [
         "0",
         "2024-11-01 00:00:00"
        ],
        [
         "1",
         "2024-07-01 00:00:00"
        ],
        [
         "2",
         "2024-11-01 00:00:00"
        ],
        [
         "3",
         "2024-11-01 00:00:00"
        ],
        [
         "4",
         "2024-11-01 00:00:00"
        ]
       ],
       "shape": {
        "columns": 1,
        "rows": 5
       }
      },
      "text/plain": [
       "0   2024-11-01\n",
       "1   2024-07-01\n",
       "2   2024-11-01\n",
       "3   2024-11-01\n",
       "4   2024-11-01\n",
       "Name: PostedDate, dtype: datetime64[us]"
      ]
     },
     "execution_count": 26,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "used_cars_dataset[\"PostedDate\"].head()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "826f5521-ef52-4b67-a59f-1a46ab26a8f6",
   "metadata": {},
   "source": [
    "# Extracting Date Features"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "d23ef5c0-a351-4265-ab03-468ce9c8bb3d",
   "metadata": {},
   "outputs": [],
   "source": [
    "# Extracting year, month and day\n",
    "used_cars_dataset[\"PostedYear\"] = used_cars_dataset[\"PostedDate\"].dt.year\n",
    "used_cars_dataset[\"PostedMonth\"] = used_cars_dataset[\"PostedDate\"].dt.month\n",
    "used_cars_dataset[\"PostedDay\"] = used_cars_dataset[\"PostedDate\"].dt.day"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "1ff5eaf3-a9bc-4436-bf9a-af805bc3095f",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "PostedDate",
         "rawType": "datetime64[us]",
         "type": "datetime"
        },
        {
         "name": "PostedYear",
         "rawType": "int32",
         "type": "integer"
        },
        {
         "name": "PostedMonth",
         "rawType": "int32",
         "type": "integer"
        },
        {
         "name": "PostedDay",
         "rawType": "int32",
         "type": "integer"
        }
       ],
       "ref": "5fd9b404-af24-4b35-8eaf-27ebb68f01ab",
       "rows": [
        [
         "0",
         "2024-11-01 00:00:00",
         "2024",
         "11",
         "1"
        ],
        [
         "1",
         "2024-07-01 00:00:00",
         "2024",
         "7",
         "1"
        ],
        [
         "2",
         "2024-11-01 00:00:00",
         "2024",
         "11",
         "1"
        ],
        [
         "3",
         "2024-11-01 00:00:00",
         "2024",
         "11",
         "1"
        ],
        [
         "4",
         "2024-11-01 00:00:00",
         "2024",
         "11",
         "1"
        ]
       ],
       "shape": {
        "columns": 4,
        "rows": 5
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>PostedDate</th>\n",
       "      <th>PostedYear</th>\n",
       "      <th>PostedMonth</th>\n",
       "      <th>PostedDay</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>2024-11-01</td>\n",
       "      <td>2024</td>\n",
       "      <td>11</td>\n",
       "      <td>1</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>2024-07-01</td>\n",
       "      <td>2024</td>\n",
       "      <td>7</td>\n",
       "      <td>1</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>2024-11-01</td>\n",
       "      <td>2024</td>\n",
       "      <td>11</td>\n",
       "      <td>1</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>2024-11-01</td>\n",
       "      <td>2024</td>\n",
       "      <td>11</td>\n",
       "      <td>1</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4</th>\n",
       "      <td>2024-11-01</td>\n",
       "      <td>2024</td>\n",
       "      <td>11</td>\n",
       "      <td>1</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "  PostedDate  PostedYear  PostedMonth  PostedDay\n",
       "0 2024-11-01        2024           11          1\n",
       "1 2024-07-01        2024            7          1\n",
       "2 2024-11-01        2024           11          1\n",
       "3 2024-11-01        2024           11          1\n",
       "4 2024-11-01        2024           11          1"
      ]
     },
     "execution_count": 28,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "# Checking the new columns:\n",
    "\n",
    "used_cars_dataset[[\"PostedDate\", \"PostedYear\", \"PostedMonth\", \"PostedDay\"]].head()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "a6e35caa-ae8d-49f7-8c1a-80404d8d1202",
   "metadata": {},
   "source": [
    "# Encoding Categorical Variables\n",
    "\n",
    "- Machine learning algorithms cannot process text values directly. Therefore, categorical variables are converted into numerical values using One-Hot Encoding."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "ed68db83-c034-4370-a817-0ee786fd0115",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "Brand",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "model",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "Year",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "Age",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "kmDriven",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "Transmission",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "Owner",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "FuelType",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "PostedDate",
         "rawType": "datetime64[us]",
         "type": "datetime"
        },
        {
         "name": "AdditionInfo",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "AskPrice",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "PostedYear",
         "rawType": "int32",
         "type": "integer"
        },
        {
         "name": "PostedMonth",
         "rawType": "int32",
         "type": "integer"
        },
        {
         "name": "PostedDay",
         "rawType": "int32",
         "type": "integer"
        }
       ],
       "ref": "f0b9818b-5e58-4893-8d90-a80de57f62df",
       "rows": [
        [
         "0",
         "Unknown",
         "Wagon-R",
         "2001.0",
         "23.0",
         "98000.0",
         "Automatic",
         "second",
         "Unknown",
         "2024-11-01 00:00:00",
         "Honda City v teck in mint condition, valid genuine car,",
         "195000",
         "2024",
         "11",
         "1"
        ],
        [
         "1",
         "Toyota",
         "Wagon-R",
         "2018.0",
         "15.0",
         "190000.0",
         "Manual",
         "second",
         "Diesel",
         "2024-07-01 00:00:00",
         "Toyota Innova 2.5 G (Diesel) 7 Seater, 2009, Diesel",
         "375000",
         "2024",
         "7",
         "1"
        ],
        [
         "2",
         "Volkswagen",
         "Wagon-R",
         "2010.0",
         "7.0",
         "65200.0",
         "Manual",
         "first",
         "Petrol",
         "2024-11-01 00:00:00",
         "Volkswagen Vento 2010-2013 Diesel Breeze, 2010, Diesel",
         "184999",
         "2024",
         "11",
         "1"
        ],
        [
         "3",
         "Unknown",
         "Swift",
         "2017.0",
         "7.0",
         "65200.0",
         "Manual",
         "second",
         "Unknown",
         "2024-11-01 00:00:00",
         "Maruti Suzuki Swift 2017 Diesel Good Condition",
         "565000",
         "2024",
         "11",
         "1"
        ],
        [
         "4",
         "Maruti Suzuki",
         "Wagon-R",
         "2019.0",
         "5.0",
         "65200.0",
         "Automatic",
         "second",
         "Unknown",
         "2024-11-01 00:00:00",
         "Maruti Suzuki Baleno Alpha CVT, 2019, Petrol",
         "685000",
         "2024",
         "11",
         "1"
        ]
       ],
       "shape": {
        "columns": 14,
        "rows": 5
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>Brand</th>\n",
       "      <th>model</th>\n",
       "      <th>Year</th>\n",
       "      <th>Age</th>\n",
       "      <th>kmDriven</th>\n",
       "      <th>Transmission</th>\n",
       "      <th>Owner</th>\n",
       "      <th>FuelType</th>\n",
       "      <th>PostedDate</th>\n",
       "      <th>AdditionInfo</th>\n",
       "      <th>AskPrice</th>\n",
       "      <th>PostedYear</th>\n",
       "      <th>PostedMonth</th>\n",
       "      <th>PostedDay</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>Unknown</td>\n",
       "      <td>Wagon-R</td>\n",
       "      <td>2001.0</td>\n",
       "      <td>23.0</td>\n",
       "      <td>98000.0</td>\n",
       "      <td>Automatic</td>\n",
       "      <td>second</td>\n",
       "      <td>Unknown</td>\n",
       "      <td>2024-11-01</td>\n",
       "      <td>Honda City v teck in mint condition, valid gen...</td>\n",
       "      <td>195000</td>\n",
       "      <td>2024</td>\n",
       "      <td>11</td>\n",
       "      <td>1</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>Toyota</td>\n",
       "      <td>Wagon-R</td>\n",
       "      <td>2018.0</td>\n",
       "      <td>15.0</td>\n",
       "      <td>190000.0</td>\n",
       "      <td>Manual</td>\n",
       "      <td>second</td>\n",
       "      <td>Diesel</td>\n",
       "      <td>2024-07-01</td>\n",
       "      <td>Toyota Innova 2.5 G (Diesel) 7 Seater, 2009, D...</td>\n",
       "      <td>375000</td>\n",
       "      <td>2024</td>\n",
       "      <td>7</td>\n",
       "      <td>1</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>Volkswagen</td>\n",
       "      <td>Wagon-R</td>\n",
       "      <td>2010.0</td>\n",
       "      <td>7.0</td>\n",
       "      <td>65200.0</td>\n",
       "      <td>Manual</td>\n",
       "      <td>first</td>\n",
       "      <td>Petrol</td>\n",
       "      <td>2024-11-01</td>\n",
       "      <td>Volkswagen Vento 2010-2013 Diesel Breeze, 2010...</td>\n",
       "      <td>184999</td>\n",
       "      <td>2024</td>\n",
       "      <td>11</td>\n",
       "      <td>1</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>Unknown</td>\n",
       "      <td>Swift</td>\n",
       "      <td>2017.0</td>\n",
       "      <td>7.0</td>\n",
       "      <td>65200.0</td>\n",
       "      <td>Manual</td>\n",
       "      <td>second</td>\n",
       "      <td>Unknown</td>\n",
       "      <td>2024-11-01</td>\n",
       "      <td>Maruti Suzuki Swift 2017 Diesel Good Condition</td>\n",
       "      <td>565000</td>\n",
       "      <td>2024</td>\n",
       "      <td>11</td>\n",
       "      <td>1</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4</th>\n",
       "      <td>Maruti Suzuki</td>\n",
       "      <td>Wagon-R</td>\n",
       "      <td>2019.0</td>\n",
       "      <td>5.0</td>\n",
       "      <td>65200.0</td>\n",
       "      <td>Automatic</td>\n",
       "      <td>second</td>\n",
       "      <td>Unknown</td>\n",
       "      <td>2024-11-01</td>\n",
       "      <td>Maruti Suzuki Baleno Alpha CVT, 2019, Petrol</td>\n",
       "      <td>685000</td>\n",
       "      <td>2024</td>\n",
       "      <td>11</td>\n",
       "      <td>1</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "           Brand    model    Year   Age  kmDriven Transmission   Owner  \\\n",
       "0        Unknown  Wagon-R  2001.0  23.0   98000.0    Automatic  second   \n",
       "1         Toyota  Wagon-R  2018.0  15.0  190000.0       Manual  second   \n",
       "2     Volkswagen  Wagon-R  2010.0   7.0   65200.0       Manual   first   \n",
       "3        Unknown    Swift  2017.0   7.0   65200.0       Manual  second   \n",
       "4  Maruti Suzuki  Wagon-R  2019.0   5.0   65200.0    Automatic  second   \n",
       "\n",
       "  FuelType PostedDate                                       AdditionInfo  \\\n",
       "0  Unknown 2024-11-01  Honda City v teck in mint condition, valid gen...   \n",
       "1   Diesel 2024-07-01  Toyota Innova 2.5 G (Diesel) 7 Seater, 2009, D...   \n",
       "2   Petrol 2024-11-01  Volkswagen Vento 2010-2013 Diesel Breeze, 2010...   \n",
       "3  Unknown 2024-11-01     Maruti Suzuki Swift 2017 Diesel Good Condition   \n",
       "4  Unknown 2024-11-01       Maruti Suzuki Baleno Alpha CVT, 2019, Petrol   \n",
       "\n",
       "   AskPrice  PostedYear  PostedMonth  PostedDay  \n",
       "0    195000        2024           11          1  \n",
       "1    375000        2024            7          1  \n",
       "2    184999        2024           11          1  \n",
       "3    565000        2024           11          1  \n",
       "4    685000        2024           11          1  "
      ]
     },
     "execution_count": 29,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "# Verification \n",
    "\n",
    "used_cars_dataset.head()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "c204c7bf-909a-4a7e-ad63-72f6284a9a98",
   "metadata": {},
   "outputs": [],
   "source": [
    "used_cars_dataset = pd.get_dummies(\n",
    "    used_cars_dataset,\n",
    "    columns=[\n",
    "        \"Brand\",\n",
    "        \"model\",\n",
    "        \"Transmission\",\n",
    "        \"Owner\",\n",
    "        \"FuelType\"\n",
    "    ],\n",
    "    drop_first=True\n",
    ")"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "e61927d9-088c-4f1e-801a-28a9d70954bc",
   "metadata": {},
   "source": [
    "# Feature Selection.\n",
    "\n",
    "The selected features were chosen because they contain information likely to influence the selling price of a used car, while irrelevant or unsuitable columns (AskPrice, PostedDate, and AdditionInfo) were excluded to improve model performance and ensure compatibility with the regression model."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "cb24746c-9830-4506-9610-20a127898c2b",
   "metadata": {},
   "outputs": [],
   "source": [
    "# Select the features (independent variables)\n",
    "X = used_cars_dataset.drop(\n",
    "    columns=[\"AskPrice\", \"PostedDate\", \"AdditionInfo\"]\n",
    ")\n",
    "\n",
    "# Select the target (dependent variable)\n",
    "y = used_cars_dataset[\"AskPrice\"]"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "e898af7b-db87-44d0-9183-955004ebb8c5",
   "metadata": {},
   "source": [
    "# Verifying the Features and Target"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "f8325b3a-aae4-4a08-a2e1-7b6e44feb581",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Features (X): (14922, 454)\n",
      "Target (y): (14922,)\n"
     ]
    }
   ],
   "source": [
    "print(\"Features (X):\", X.shape)\n",
    "print(\"Target (y):\", y.shape)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "176a5e5e-76cf-4cb7-acc4-b16c21011f48",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "Year",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "Age",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "kmDriven",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "PostedYear",
         "rawType": "int32",
         "type": "integer"
        },
        {
         "name": "PostedMonth",
         "rawType": "int32",
         "type": "integer"
        },
        {
         "name": "PostedDay",
         "rawType": "int32",
         "type": "integer"
        },
        {
         "name": "Brand_Audi",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_BMW",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Bajaj",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Bentley",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Chevrolet",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Citroen",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Datsun",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Fiat",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Force",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Ford",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Honda",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Hummer",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Hyundai",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Isuzu",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Jaguar",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Jeep",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Kia",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Lamborghini",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Land Rover",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Lexus",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_MG",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Mahindra",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Maruti Suzuki",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Maserati",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Mercedes-Benz",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Mini",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Mitsubishi",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Nissan",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Opel",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Porsche",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Renault",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Rolls-Royce",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Skoda",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Ssangyong",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Tata",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Toyota",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Toyota Land",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Unknown",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Volkswagen",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Brand_Volvo",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_1000",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_2 Series",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_2.8 Legender 4X2",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_2.9 Sportback",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_3 DOOR",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_3 Series",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_3 Series GT",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_3 Series Gran Limousine",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_5 Series",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_5 Series Gt",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_6 Series",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_6 Series GT",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_7 Series",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_718",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_718 CAYMAN",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_800",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_A Class",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_A-Class Limousine",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_A-Star",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_A3",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_A3 Cabriolet",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_A4",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_A5",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_A6",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_A8",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_A8 L",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_AMG GLE Coupe",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_ASTOR",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Accent",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Accent Hatchback",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Accord",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Alcazar",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Alto",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Alto 800",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Alto K10",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Alto-800",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Alto-K10",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Altroz",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Alturas G4",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Amaze",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Ambassador",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Ameo",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Aria",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Aspire",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Aura",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_B Class",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_BRV",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Baleno",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Baleno-RS",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Beat",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Beetle",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Bolero",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Bolero Neo",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Bolero Neo Plus",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Bolero Power Plus",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Bolt",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Boxster",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Brezza",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Brio",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_C Class",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_C-Class",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_C5 Aircross",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_CERATO",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_CLA",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_CLS-Class",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_CR-V",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_CRV",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Camry",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Captiva",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Captur",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Carens",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Carnival",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Cayenne",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Cayenne Coupe",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Cayman",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Celerio",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Celerio X",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Celerio-X",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Ciaz",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_City",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_City Hybrid eHEV",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_City ZX",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Civic",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Compass",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Cooper",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Cooper 3 DOOR",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Cooper 5 DOOR",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Cooper Clubman",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Cooper Convertible",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Cooper Countryman",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Cooper S",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Corolla",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Corolla Altis",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Corsa",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Countryman",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Creta",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Creta Facelift",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_CrossPolo",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Cruiser",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Cruiser Prado",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Cruze",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_D-Max V-Cross",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Defender",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Discovery",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Discovery Sport",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Duster",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Dzire",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_E-Class",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_EON",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_ES",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Ecosport",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Eeco",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Elantra",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Elevate",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Elite i20",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Endeavour",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Enjoy",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Eon",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Ertiga",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Escort",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Esteem",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Estilo",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Estima",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Etios",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Etios Cross",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Etios Liva",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Exter",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_F-Pace",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Fabia",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Fiesta",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Fiesta Classic",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Figo",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Figo Aspire",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Five-door Thar",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Fluence",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Fluidic Verna",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Fortuner",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Free Style",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Freelander 2",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Fronx",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Fronx ",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_G",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_G Class",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_G-Class",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_GL-Class",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_GLA",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_GLA Class",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_GLC",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_GLC Class",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_GLE",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_GLE COUPE",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_GLE Class",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_GLS",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_GO",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_GO Plus",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_GTI",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Getz",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Getz Prime",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Glanza",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Gloster",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Grand Punto",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Grand Vitara",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Grand i10",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Grand i10 Nios",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Grand i10 Prime",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Grande Punto",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Gypsy",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_H2",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_H5x",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Harrier",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Harrier EV",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Hector",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Hector Plus",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Hexa",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Hi-Lande Isuzu Hi-Lander",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Ignis",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Ikon",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Imperio",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Indica",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Indica Ev2",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Indica V2",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Indica Vista",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Indigo Cs",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Indigo Ecs",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Indigo Marina",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Innova",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Innova Crysta",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Innova Hycross",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Jazz",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Jeep",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Jetta",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Jimny",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_KUV 100",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_KUV100 NXT",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_KWID",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Karoq",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Kicks",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Kiger",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Kodiaq",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Kushaq",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_LS",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Land Cruiser",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Land Cruiser Prado",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Laura",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Linea",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Lodgy",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Logan",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_M-Class",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_M2",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_M340i",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_MICRA PRIMO",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_MU-X",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_MUX",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Macan",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Magnite",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Manza",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Marazzo",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Marshal",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Maxx",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Meridian",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Micra",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Micra Active",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Mobilio",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Motors FM Gurkha",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Motors FM Trax Cruiser",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Mustang",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_NX",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Nano",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Nano Genx",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_New Accord",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_New Elantra",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_New Santro",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_New Verna",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_New i20",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_New-gen Swift",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Nexon",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Nuvosport",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Octavia",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Omni",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Optra",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Optra Magnum",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_OptraSRV",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Others",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Outlander",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_PATROL",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Pajero",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Pajero Sport",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Panamera",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Passat",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Phantom Series II",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Polo",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Polo GTI",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Pulse",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Punch ",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Punch EV",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Punto",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Punto EVO",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Punto Pure",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Q2",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Q3",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Q3 Sportback",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Q5",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Q7",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Qualis",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Quanto",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_R-Class",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_RE60",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_RS7",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_RX",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Range Rover",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Range Rover Evoque",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Range Rover Sport",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Range Rover Velar",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Rapid",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Redi Go",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_RediGO",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Renault Logan",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Rexton",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Rhino Rx",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Ritz",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_S Cross",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_S-Class",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_S-Cross",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_S-Cross1",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_S-Presso",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_S60",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_S60 Cross Country",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_S90",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_SX4",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Safari",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Safari Storme",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Sail",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Sail U-VA",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Santa Fe",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Santro",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Santro Xing",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Scala",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Scorpio",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Scorpio Classic",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Scorpio N",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Scorpio-N",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Seltos",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Slavia",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Sonata",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Sonata Embera",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Sonata Transform",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Sonet",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Spark",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Ssangyong Rexton",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Ssangyong-Rexton",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Stingray",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Sumo",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Sumo Gold",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Sumo Victa",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Sunny",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Superb",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Swift",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Swift Dzire",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Swift-Dzire",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Swift-Dzire-Tour",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Sx4",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_T-ROC",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_TUV",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_TUV 300",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Taigun",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Tavera",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Teana",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Terrano",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Thar",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Thar Roxx",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Tiago",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Tiago Nrg",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Tigor",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Tiguan",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Tiguan All Space",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Trailblazer",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Triber",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Tucson",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Urban Cruiser",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Urban Cruiser Hyryder",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Urus",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_V-Class",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_V40 Cross Country",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_VELLFIRE",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Vento",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_VentoTest",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Venture",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Ventury",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Venue",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Venue N Line",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Verito",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Verito Vibe",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Verna",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Versa",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Virtus",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Vista Tech",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Vitara Brezza",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Vitara-Brezza",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_WR-V",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_WRV",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Wagon R",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Wagon R 1.0",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Wagon-R",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Wagon-R-1-0",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Wagon-R-Stingray",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Wrangler",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_X-Trail",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_X1",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_X3",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_X4",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_X5",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_X6",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_X7",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_XC 90",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_XC40",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_XC60",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_XC90",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_XE",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_XF",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_XJ",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_XL6",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_XUV 300",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_XUV 3XO",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_XUV300",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_XUV500",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_XUV700",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Xcent",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Xcent Prime",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Xylo",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Yaris",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Yeti",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Z4",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Zen Estilo",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Zen-Estilo",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_Zest",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_i10",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_i20",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_i20 Active",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_i20 N Line",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_maruti-suzuki-brezza",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_maruti-suzuki-dzire",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "model_tata-punch",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Transmission_Manual",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "Owner_second",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "FuelType_Hybrid/CNG",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "FuelType_Petrol",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "FuelType_Unknown",
         "rawType": "bool",
         "type": "boolean"
        },
        {
         "name": "FuelType_hybrid",
         "rawType": "bool",
         "type": "boolean"
        }
       ],
       "ref": "4e6cead5-4de1-4cf4-a24b-44f6b1110f85",
       "rows": [
        [
         "0",
         "2001.0",
         "23.0",
         "98000.0",
         "2024",
         "11",
         "1",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "True",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "True",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "True",
         "False",
         "False",
         "True",
         "False"
        ],
        [
         "1",
         "2018.0",
         "15.0",
         "190000.0",
         "2024",
         "7",
         "1",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "True",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "True",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "True",
         "True",
         "False",
         "False",
         "False",
         "False"
        ],
        [
         "2",
         "2010.0",
         "7.0",
         "65200.0",
         "2024",
         "11",
         "1",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "True",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "True",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "True",
         "False",
         "False",
         "True",
         "False",
         "False"
        ],
        [
         "3",
         "2017.0",
         "7.0",
         "65200.0",
         "2024",
         "11",
         "1",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "True",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "True",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "True",
         "True",
         "False",
         "False",
         "True",
         "False"
        ],
        [
         "4",
         "2019.0",
         "5.0",
         "65200.0",
         "2024",
         "11",
         "1",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "True",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "True",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "False",
         "True",
         "False",
         "False",
         "True",
         "False"
        ]
       ],
       "shape": {
        "columns": 454,
        "rows": 5
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>Year</th>\n",
       "      <th>Age</th>\n",
       "      <th>kmDriven</th>\n",
       "      <th>PostedYear</th>\n",
       "      <th>PostedMonth</th>\n",
       "      <th>PostedDay</th>\n",
       "      <th>Brand_Audi</th>\n",
       "      <th>Brand_BMW</th>\n",
       "      <th>Brand_Bajaj</th>\n",
       "      <th>Brand_Bentley</th>\n",
       "      <th>...</th>\n",
       "      <th>model_i20 N Line</th>\n",
       "      <th>model_maruti-suzuki-brezza</th>\n",
       "      <th>model_maruti-suzuki-dzire</th>\n",
       "      <th>model_tata-punch</th>\n",
       "      <th>Transmission_Manual</th>\n",
       "      <th>Owner_second</th>\n",
       "      <th>FuelType_Hybrid/CNG</th>\n",
       "      <th>FuelType_Petrol</th>\n",
       "      <th>FuelType_Unknown</th>\n",
       "      <th>FuelType_hybrid</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>2001.0</td>\n",
       "      <td>23.0</td>\n",
       "      <td>98000.0</td>\n",
       "      <td>2024</td>\n",
       "      <td>11</td>\n",
       "      <td>1</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>...</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>True</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>True</td>\n",
       "      <td>False</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>2018.0</td>\n",
       "      <td>15.0</td>\n",
       "      <td>190000.0</td>\n",
       "      <td>2024</td>\n",
       "      <td>7</td>\n",
       "      <td>1</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>...</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>True</td>\n",
       "      <td>True</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>2010.0</td>\n",
       "      <td>7.0</td>\n",
       "      <td>65200.0</td>\n",
       "      <td>2024</td>\n",
       "      <td>11</td>\n",
       "      <td>1</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>...</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>True</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>True</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>2017.0</td>\n",
       "      <td>7.0</td>\n",
       "      <td>65200.0</td>\n",
       "      <td>2024</td>\n",
       "      <td>11</td>\n",
       "      <td>1</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>...</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>True</td>\n",
       "      <td>True</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>True</td>\n",
       "      <td>False</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4</th>\n",
       "      <td>2019.0</td>\n",
       "      <td>5.0</td>\n",
       "      <td>65200.0</td>\n",
       "      <td>2024</td>\n",
       "      <td>11</td>\n",
       "      <td>1</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>...</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>True</td>\n",
       "      <td>False</td>\n",
       "      <td>False</td>\n",
       "      <td>True</td>\n",
       "      <td>False</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "<p>5 rows × 454 columns</p>\n",
       "</div>"
      ],
      "text/plain": [
       "     Year   Age  kmDriven  PostedYear  PostedMonth  PostedDay  Brand_Audi  \\\n",
       "0  2001.0  23.0   98000.0        2024           11          1       False   \n",
       "1  2018.0  15.0  190000.0        2024            7          1       False   \n",
       "2  2010.0   7.0   65200.0        2024           11          1       False   \n",
       "3  2017.0   7.0   65200.0        2024           11          1       False   \n",
       "4  2019.0   5.0   65200.0        2024           11          1       False   \n",
       "\n",
       "   Brand_BMW  Brand_Bajaj  Brand_Bentley  ...  model_i20 N Line  \\\n",
       "0      False        False          False  ...             False   \n",
       "1      False        False          False  ...             False   \n",
       "2      False        False          False  ...             False   \n",
       "3      False        False          False  ...             False   \n",
       "4      False        False          False  ...             False   \n",
       "\n",
       "   model_maruti-suzuki-brezza  model_maruti-suzuki-dzire  model_tata-punch  \\\n",
       "0                       False                      False             False   \n",
       "1                       False                      False             False   \n",
       "2                       False                      False             False   \n",
       "3                       False                      False             False   \n",
       "4                       False                      False             False   \n",
       "\n",
       "   Transmission_Manual  Owner_second  FuelType_Hybrid/CNG  FuelType_Petrol  \\\n",
       "0                False          True                False            False   \n",
       "1                 True          True                False            False   \n",
       "2                 True         False                False             True   \n",
       "3                 True          True                False            False   \n",
       "4                False          True                False            False   \n",
       "\n",
       "   FuelType_Unknown  FuelType_hybrid  \n",
       "0              True            False  \n",
       "1             False            False  \n",
       "2             False            False  \n",
       "3              True            False  \n",
       "4              True            False  \n",
       "\n",
       "[5 rows x 454 columns]"
      ]
     },
     "execution_count": 33,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "X.head()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "e7b22870-5297-4930-9f16-05c9b168bdcd",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "AskPrice",
         "rawType": "int64",
         "type": "integer"
        }
       ],
       "ref": "3b5a8393-d86d-48f3-953e-2911b09dc394",
       "rows": [
        [
         "0",
         "195000"
        ],
        [
         "1",
         "375000"
        ],
        [
         "2",
         "184999"
        ],
        [
         "3",
         "565000"
        ],
        [
         "4",
         "685000"
        ]
       ],
       "shape": {
        "columns": 1,
        "rows": 5
       }
      },
      "text/plain": [
       "0    195000\n",
       "1    375000\n",
       "2    184999\n",
       "3    565000\n",
       "4    685000\n",
       "Name: AskPrice, dtype: int64"
      ]
     },
     "execution_count": 34,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "y.head()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "ff76c01c-5d34-40b7-b02c-faba92b67f20",
   "metadata": {},
   "source": [
    "# Modeling & Evaluation "
   ]
  },
  {
   "cell_type": "markdown",
   "id": "a08b178a-831a-472d-9a06-3d0e46ed2e19",
   "metadata": {},
   "source": [
    "# Spliting the Dataset\n",
    "\n",
    "The dataset was successfully split into training and testing sets. The training set contains 80% of the observations and is used to train the models, while the remaining 20% is used to evaluate their performance on unseen data. Setting random_state=42 ensures that the split is reproducible."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "0c89c87e-e222-4b00-a0d9-616232bde580",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Training Features: (11937, 454)\n",
      "Testing Features: (2985, 454)\n",
      "Training Target: (11937,)\n",
      "Testing Target: (2985,)\n"
     ]
    }
   ],
   "source": [
    "from sklearn.model_selection import train_test_split\n",
    "\n",
    "# Split the data into training and testing sets\n",
    "X_train, X_test, y_train, y_test = train_test_split(\n",
    "    X,\n",
    "    y,\n",
    "    test_size=0.20,\n",
    "    random_state=42\n",
    ")\n",
    "\n",
    "# Display the dimensions of the datasets\n",
    "print(\"Training Features:\", X_train.shape)\n",
    "print(\"Testing Features:\", X_test.shape)\n",
    "print(\"Training Target:\", y_train.shape)\n",
    "print(\"Testing Target:\", y_test.shape)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "94ba4c3e-58a8-4982-b4cb-630a47192bf0",
   "metadata": {},
   "source": [
    "# Training the Baseline Model (Linear Regression)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "7bdd3a99-542c-4665-a9df-8fca00b6e7ab",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Linear Regression model trained successfully.\n"
     ]
    }
   ],
   "source": [
    "from sklearn.linear_model import LinearRegression\n",
    "\n",
    "# Create the Linear Regression model\n",
    "lr_model = LinearRegression()\n",
    "\n",
    "# Train the model\n",
    "lr_model.fit(X_train, y_train)\n",
    "\n",
    "print(\"Linear Regression model trained successfully.\")"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "027cad01-3162-4bf1-9fae-7c4bcd1b01a3",
   "metadata": {},
   "source": [
    "# Make Predictions\n",
    "\n",
    "After training the Linear Regression model, predictions are generated using the testing dataset. These predicted values will later be compared with the actual selling prices to evaluate the model's performance."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "1f67df5c-ab18-43e9-8aa6-3fd0478d7c89",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "[ 325589.56707159  489639.99915517 2808362.10008585  291466.26659374\n",
      "  880408.12575094]\n"
     ]
    }
   ],
   "source": [
    "# Predict the selling prices\n",
    "y_pred_lr = lr_model.predict(X_test)\n",
    "\n",
    "# Display the first five predictions\n",
    "print(y_pred_lr[:5])"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "f9be2d6c-e3c2-421e-895a-810356827558",
   "metadata": {},
   "source": [
    "# Evaluate the Baseline Model\n",
    "\n",
    "The performance of the Linear Regression model is evaluated using four regression metrics:\n",
    "\n",
    "Mean Absolute Error (MAE): Measures the average absolute difference between actual and predicted prices. Lower values indicate better performance.\n",
    "Mean Squared Error (MSE): Measures the average squared prediction error. Larger errors are penalized more heavily.\n",
    "Root Mean Squared Error (RMSE): The square root of the MSE, expressed in the same units as the target variable (AskPrice).\n",
    "R² Score: Indicates how much of the variation in vehicle prices is explained by the model. Values closer to 1 indicate better performance."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "f4dbe080-e477-4b15-89fd-b72374cc86ec",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Linear Regression Performance\n",
      "-----------------------------\n",
      "MAE : 587251.51\n",
      "MSE : 1787100978661.35\n",
      "RMSE: 1336824.96\n",
      "R² Score: 0.3102\n"
     ]
    }
   ],
   "source": [
    "from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score\n",
    "import numpy as np\n",
    "\n",
    "# Calculate evaluation metrics\n",
    "mae_lr = mean_absolute_error(y_test, y_pred_lr)\n",
    "mse_lr = mean_squared_error(y_test, y_pred_lr)\n",
    "rmse_lr = np.sqrt(mse_lr)\n",
    "r2_lr = r2_score(y_test, y_pred_lr)\n",
    "\n",
    "# Display the results\n",
    "print(\"Linear Regression Performance\")\n",
    "print(\"-----------------------------\")\n",
    "print(f\"MAE : {mae_lr:.2f}\")\n",
    "print(f\"MSE : {mse_lr:.2f}\")\n",
    "print(f\"RMSE: {rmse_lr:.2f}\")\n",
    "print(f\"R² Score: {r2_lr:.4f}\")"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "e802f064-56d7-4cb0-9b44-12bf939f7dc0",
   "metadata": {},
   "source": [
    "# Cross-Validation"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "3ebbdb90-bcd1-4ce4-bc1c-e8c857b6236c",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Cross-Validation R² Scores: [0.21156228 0.21576218 0.26073437 0.3408146  0.32046481]\n",
      "Average R² Score: 0.26986764946469277\n"
     ]
    }
   ],
   "source": [
    "from sklearn.model_selection import cross_val_score\n",
    "\n",
    "# Perform 5-fold cross-validation\n",
    "cv_scores_lr = cross_val_score(\n",
    "    lr_model,\n",
    "    X,\n",
    "    y,\n",
    "    cv=5,\n",
    "    scoring=\"r2\"\n",
    ")\n",
    "\n",
    "print(\"Cross-Validation R² Scores:\", cv_scores_lr)\n",
    "print(\"Average R² Score:\", cv_scores_lr.mean())"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "009efc6b-fb2a-4e0a-a00f-1d3a4a3a6b2c",
   "metadata": {},
   "source": [
    "# Conclusion\n",
    "\n",
    "The Linear Regression model was trained successfully and evaluated using both a train/test split and 5-fold cross-validation. The evaluation metrics (MAE, MSE, RMSE, and R² score) provide a baseline against which a more advanced model can be compared. The average cross-validation R² score indicates how consistently the model performs across different subsets of the dataset."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "fa28bd94-6987-42e4-a71c-6889435d2e43",
   "metadata": {},
   "source": [
    "# Train the Improved Model (Random Forest Regressor)\n",
    "\n",
    "It was chosen because used car prices are influenced by complex relationships between features such as age, mileage, brand, fuel type, and transmission, which may not be captured well by a simple linear model."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "75945b85-2c1c-4458-8de0-124570347071",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Random Forest model trained successfully.\n"
     ]
    }
   ],
   "source": [
    "from sklearn.ensemble import RandomForestRegressor\n",
    "\n",
    "# Create the Random Forest model\n",
    "rf_model = RandomForestRegressor(\n",
    "    random_state=42\n",
    ")\n",
    "\n",
    "# Train the model\n",
    "rf_model.fit(X_train, y_train)\n",
    "\n",
    "print(\"Random Forest model trained successfully.\")"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "68459d7e-0244-4a38-9e58-c0e36274e52e",
   "metadata": {},
   "source": [
    "# Make Predictions\n",
    "\n",
    "The trained Random Forest model is used to predict the selling prices of vehicles in the testing dataset. These predictions will be compared with the actual selling prices to evaluate the model's performance."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "ebcf93ec-adc3-4e71-b0e4-0ded84779755",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "[264269.92 492425.   974425.57 519439.91 373190.  ]\n"
     ]
    }
   ],
   "source": [
    "# Predict the selling prices\n",
    "y_pred_rf = rf_model.predict(X_test)\n",
    "\n",
    "# Display the first five predictions\n",
    "print(y_pred_rf[:5])"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "f589af85-fff1-44bb-9939-e60f37c69411",
   "metadata": {},
   "source": [
    "# Evaluating the Improved Model"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "e1a9d27a-c320-4189-8b0e-583dcb1f8e4c",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Random Forest Performance\n",
      "--------------------------\n",
      "MAE : 425785.36\n",
      "MSE : 1564089238388.46\n",
      "RMSE: 1250635.53\n",
      "R² Score: 0.3962\n"
     ]
    }
   ],
   "source": [
    "from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score\n",
    "import numpy as np\n",
    "\n",
    "# Calculate evaluation metrics\n",
    "mae_rf = mean_absolute_error(y_test, y_pred_rf)\n",
    "mse_rf = mean_squared_error(y_test, y_pred_rf)\n",
    "rmse_rf = np.sqrt(mse_rf)\n",
    "r2_rf = r2_score(y_test, y_pred_rf)\n",
    "\n",
    "print(\"Random Forest Performance\")\n",
    "print(\"--------------------------\")\n",
    "print(f\"MAE : {mae_rf:.2f}\")\n",
    "print(f\"MSE : {mse_rf:.2f}\")\n",
    "print(f\"RMSE: {rmse_rf:.2f}\")\n",
    "print(f\"R² Score: {r2_rf:.4f}\")"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "977d1d33-c343-42ba-9275-2e9d7b8312d1",
   "metadata": {},
   "source": [
    "# Cross-Validation\n",
    "\n",
    "To further assess the reliability of the Random Forest model, 5-fold cross-validation was performed. This provides a more robust estimate of the model's performance by evaluating it across multiple training and validation splits."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "efa00177-9f5d-4334-a807-de3a8bbfce72",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Cross-Validation R² Scores: [0.27457555 0.28412327 0.36704221 0.6749542  0.57039798]\n",
      "Average R² Score: 0.43421864250304304\n"
     ]
    }
   ],
   "source": [
    "from sklearn.model_selection import cross_val_score\n",
    "\n",
    "# Perform 5-fold cross-validation\n",
    "cv_scores_rf = cross_val_score(\n",
    "    rf_model,\n",
    "    X,\n",
    "    y,\n",
    "    cv=5,\n",
    "    scoring=\"r2\"\n",
    ")\n",
    "\n",
    "print(\"Cross-Validation R² Scores:\", cv_scores_rf)\n",
    "print(\"Average R² Score:\", cv_scores_rf.mean())"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "2bec3649-e46a-40a3-940f-e203232998a2",
   "metadata": {},
   "source": [
    "# Comparing the Models\n",
    "\n",
    "To determine which model performs better, the evaluation metrics of the Linear Regression and Random Forest models are compared."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "cb779fa8-61fa-4f1b-a459-b638ee6ef26c",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "Model",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "MAE",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "RMSE",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "R² Score",
         "rawType": "float64",
         "type": "float"
        }
       ],
       "ref": "bfee27cc-a914-4d8b-92dc-bb0032b9bc22",
       "rows": [
        [
         "0",
         "Linear Regression",
         "587251.5060307289",
         "1336824.9618634996",
         "0.3101518480008689"
        ],
        [
         "1",
         "Random Forest",
         "425785.36119056045",
         "1250635.5337941037",
         "0.3962377708101099"
        ]
       ],
       "shape": {
        "columns": 4,
        "rows": 2
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>Model</th>\n",
       "      <th>MAE</th>\n",
       "      <th>RMSE</th>\n",
       "      <th>R² Score</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>Linear Regression</td>\n",
       "      <td>587251.506031</td>\n",
       "      <td>1.336825e+06</td>\n",
       "      <td>0.310152</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>Random Forest</td>\n",
       "      <td>425785.361191</td>\n",
       "      <td>1.250636e+06</td>\n",
       "      <td>0.396238</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "               Model            MAE          RMSE  R² Score\n",
       "0  Linear Regression  587251.506031  1.336825e+06  0.310152\n",
       "1      Random Forest  425785.361191  1.250636e+06  0.396238"
      ]
     },
     "execution_count": 44,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "import pandas as pd\n",
    "\n",
    "comparison = pd.DataFrame({\n",
    "    \"Model\": [\"Linear Regression\", \"Random Forest\"],\n",
    "    \"MAE\": [mae_lr, mae_rf],\n",
    "    \"RMSE\": [rmse_lr, rmse_rf],\n",
    "    \"R² Score\": [r2_lr, r2_rf]\n",
    "})\n",
    "\n",
    "comparison"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "6bae86cf-db78-4aa3-b73b-314ffd22516f",
   "metadata": {},
   "source": [
    "# Codel Comparison Conclusion \n",
    "\n",
    "Random Forest model demonstrated better overall predictive performance and was therefore selected as the preferred model for further optimization."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "21544968-f626-426a-8b74-3dfaa80f7789",
   "metadata": {},
   "source": [
    "# Hyperparameter Tuning Using GridSearchCV"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "3e756e09-565b-47b5-9504-0d5c73ea9125",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Best Parameters:\n",
      "{'max_depth': None, 'min_samples_leaf': 1, 'min_samples_split': 5, 'n_estimators': 200}\n"
     ]
    }
   ],
   "source": [
    "from sklearn.model_selection import GridSearchCV\n",
    "\n",
    "# Define the parameter grid\n",
    "param_grid = {\n",
    "    \"n_estimators\": [100, 200],\n",
    "    \"max_depth\": [10, 20, None],\n",
    "    \"min_samples_split\": [2, 5],\n",
    "    \"min_samples_leaf\": [1, 2]\n",
    "}\n",
    "\n",
    "# Create the Grid Search\n",
    "grid_search = GridSearchCV(\n",
    "    estimator=RandomForestRegressor(random_state=42),\n",
    "    param_grid=param_grid,\n",
    "    cv=5,\n",
    "    scoring=\"r2\",\n",
    "    n_jobs=-1\n",
    ")\n",
    "\n",
    "# Train the Grid Search\n",
    "grid_search.fit(X_train, y_train)\n",
    "\n",
    "# Display the best parameters\n",
    "print(\"Best Parameters:\")\n",
    "print(grid_search.best_params_)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "5d041507-0e76-46ad-92da-340db2f5d684",
   "metadata": {},
   "source": [
    "# Train the Best Model"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "07dcc6d0-4e68-4815-aaf8-cbb2f3988707",
   "metadata": {},
   "outputs": [],
   "source": [
    "# Retrieve the best model\n",
    "best_rf = grid_search.best_estimator_\n",
    "\n",
    "# Make predictions\n",
    "y_pred_best = best_rf.predict(X_test)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "186d529c-3b71-4833-a267-de082bbcdade",
   "metadata": {},
   "source": [
    "# Evaluating the Tuned Model"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "a61c9d94-5634-42c6-a244-afd03dc9fbe9",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Tuned Random Forest Performance\n",
      "-------------------------------\n",
      "MAE : 415443.92\n",
      "MSE : 1496577313448.22\n",
      "RMSE: 1223346.77\n",
      "R² Score: 0.4223\n"
     ]
    }
   ],
   "source": [
    "# Calculate evaluation metrics\n",
    "mae_best = mean_absolute_error(y_test, y_pred_best)\n",
    "mse_best = mean_squared_error(y_test, y_pred_best)\n",
    "rmse_best = np.sqrt(mse_best)\n",
    "r2_best = r2_score(y_test, y_pred_best)\n",
    "\n",
    "print(\"Tuned Random Forest Performance\")\n",
    "print(\"-------------------------------\")\n",
    "print(f\"MAE : {mae_best:.2f}\")\n",
    "print(f\"MSE : {mse_best:.2f}\")\n",
    "print(f\"RMSE: {rmse_best:.2f}\")\n",
    "print(f\"R² Score: {r2_best:.4f}\")"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "b36e8007-2719-41d8-963d-fc9619522165",
   "metadata": {},
   "source": [
    "# Comparing Performance Before and After Tuning\n",
    "\n",
    "The performance of the default Random Forest model was compared with the tuned Random Forest model to determine whether hyperparameter optimization improved prediction accuracy."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "a8db6eca-5e86-42b6-bb59-3838bc3f4aa6",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "Model",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "MAE",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "RMSE",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "R² Score",
         "rawType": "float64",
         "type": "float"
        }
       ],
       "ref": "d26a8dd6-fc01-4f1d-90b7-921d13fa1eb9",
       "rows": [
        [
         "0",
         "Random Forest (Default)",
         "425785.36119056045",
         "1250635.5337941037",
         "0.3962377708101099"
        ],
        [
         "1",
         "Random Forest (Tuned)",
         "415443.9169961988",
         "1223346.7674572968",
         "0.42229840040744715"
        ]
       ],
       "shape": {
        "columns": 4,
        "rows": 2
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>Model</th>\n",
       "      <th>MAE</th>\n",
       "      <th>RMSE</th>\n",
       "      <th>R² Score</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>Random Forest (Default)</td>\n",
       "      <td>425785.361191</td>\n",
       "      <td>1.250636e+06</td>\n",
       "      <td>0.396238</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>Random Forest (Tuned)</td>\n",
       "      <td>415443.916996</td>\n",
       "      <td>1.223347e+06</td>\n",
       "      <td>0.422298</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "                     Model            MAE          RMSE  R² Score\n",
       "0  Random Forest (Default)  425785.361191  1.250636e+06  0.396238\n",
       "1    Random Forest (Tuned)  415443.916996  1.223347e+06  0.422298"
      ]
     },
     "execution_count": 48,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "comparison_tuned = pd.DataFrame({\n",
    "    \"Model\": [\n",
    "        \"Random Forest (Default)\",\n",
    "        \"Random Forest (Tuned)\"\n",
    "    ],\n",
    "    \"MAE\": [\n",
    "        mae_rf,\n",
    "        mae_best\n",
    "    ],\n",
    "    \"RMSE\": [\n",
    "        rmse_rf,\n",
    "        rmse_best\n",
    "    ],\n",
    "    \"R² Score\": [\n",
    "        r2_rf,\n",
    "        r2_best\n",
    "    ]\n",
    "})\n",
    "\n",
    "comparison_tuned"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "9637920e-3ad0-4bf8-b630-3a054fe116c5",
   "metadata": {},
   "source": [
    "# Visualizing the Model Performance"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "74e7974c-583f-49c5-8b42-3662a7f52129",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "image/png": "iVBORw0KGgoAAAANSUhEUgAAArMAAAIjCAYAAAAQgZNYAAAAOnRFWHRTb2Z0d2FyZQBNYXRwbG90bGliIHZlcnNpb24zLjEwLjksIGh0dHBzOi8vbWF0cGxvdGxpYi5vcmcvJkbTWQAAAAlwSFlzAAAPYQAAD2EBqD+naQAApLRJREFUeJzt3QV8XGXWBvBnZuLeNk3dKRVaKkihuEthcUpZFpdlcYf9kEWWIossbgss7rK4lVJc2kJLS929aeOezHy/57256SSdpDPJ+Dz/3SGdO3bnjp177nnP6/B4PB6IiIiIiMQgZ6RXQERERESkvRTMioiIiEjMUjArIiIiIjFLwayIiIiIxCwFsyIiIiISsxTMioiIiEjMUjArIiIiIjFLwayIiIiIxCwFsyIiIiISsxTMikiHOBwO/OMf/0j4rbjvvvuak23ZsmVm2zz77LNRu46xJJbXvT34vuH7h+8jEWmbglmRKPLII4+YH7Bx48a1+z7WrFljgstff/0ViWLq1Klmu9mn5ORkDBw4EKeeeiqWLFmCWPLdd9+Z16+4uDhi68BteOGFF/q87I033jCXc5tHq4aGBjzzzDMm+O3cuTNSU1PRv39/nHHGGfjll19C/vj2jox9crlc6Nu3L4455piE+lyKhEtS2B5JRLbpxRdfND+6P/30ExYtWoTtttuuXcHszTffbO5n9OjRCbXVL774Yuyyyy6oq6vDjBkz8MQTT+CDDz7A7Nmz0bNnz7CuS79+/VBVVWUC60CDWb5+p59+OvLy8kK2fvGK2/zYY4/Fxx9/jL333ht///vfTUDLAPO1117Df//7X6xYsQK9e/cO+bpMmjQJhx9+uAmu//jjDzz66KP46KOP8MMPP2zzs/mXv/wFJ510kgnERaRtCmZFosTSpUtNIPPWW2/hvPPOM4HtTTfdFOnViil77bUXjj/+ePNvZuG23357E+AygLnuuut83qaiogKZmZlBXxdm5NLS0oJ+v9K2q666ygSy9913Hy699NJml/HzxOXB4M/7ZuzYsTjllFOazu+xxx7405/+ZILaxx9/vM37ZTaXJxHZNpUZiEQJBq+dOnXChAkTTEDG877w8PNll11mMq/M2jDDxMPphYWF5tAvM5N2MGcf5rTrNnkbZvy2VY9YW1uLG2+8ETvttBNyc3PNjysDxS+//DLg57V+/XokJSWZbGNL8+fPN+v30EMPmfPMqPJ6gwcPNoFgly5dsOeee+Kzzz5De+y///5NOwrEw/d8vLlz5+Lkk08225v3b3vhhRfMc05PTzfZPGbGVq5cudX9MuM7aNAgc71dd90VX3/99VbXaa1mdt68eTjxxBPRtWtXc/shQ4bg//7v/5rWj8EYDRgwoOn1866bDOY6BsvChQtx3HHHoXv37uZ143uS61VSUtLseqFe91WrVpkg8aCDDtoqkCUGh1deeWVTVnb58uX429/+Zl4DPhbfbyeccMJWdap2/epXX31lrl9QUNCuzG7L92Nb99tazSwzu/vssw+ys7ORk5NjPu8vvfRSs+v8+OOPOPTQQ81nNyMjw1z/22+/bXadsrIys43s7xE+Nrcbj2iIxBplZkWiBINXHh5NSUkxhyeZvfn555+bglMqLy83QSUPWZ555pkm88Mg9n//+5/5IR82bBhuueUWE4iee+655ro0fvz4gNaltLQUTz31lFmPc845x/zw/ec//8EhhxxiSiACKV/o1q2b+THlId6WmeZXX33VBBgMIOxgbvLkyTj77LNNEMP1YI0jf2D5QxuoxYsXm78MUrzx8Rgw33777fB4PGbZP//5T9xwww0m0OTjb9y4EQ8++KA5VD1z5symQ/7cDsycc5syGGBNLrNtDM769OnT5vrMmjXLvCYsPeDrw0CC6/jee++Zx+frv2DBArz88ssmg5ifn29ux8A3XOsYKO748H1RU1ODiy66yAS0q1evxvvvv292vBhQhWvdGejV19ebQ/T+4OeLR0MYVDOIZODIzx137LjDw0DQGwNOvhb8fDGDGqz3o7/3ywCXn/sddtjBHGngNuO2YyaaO2c0ZcoUHHbYYWangZ83p9Np6ocZSHOngJ8r+utf/2rqn1kbPXz4cGzatAnffPON+W7h94pITPGISMT98ssvjKg8n332mTnvdrs9vXv39lxyySXNrnfjjTea67311ltb3QdvQz///LO5zjPPPLPVdfr16+c57bTTtlq+zz77mJOtvr7eU1NT0+w6RUVFnm7dunnOPPPMZsv5WDfddFObz+/xxx8315s9e3az5cOHD/fsv//+TedHjRrlmTBhgidQX375pbn/p59+2rNx40bPmjVrPB988IGnf//+HofDYbYJcT15vUmTJjW7/bJlyzwul8vzz3/+s9lyrm9SUlLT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cmeege3zzz9vAkW7vjuc685gle9rljrYO4o8IsHvcj4n1oBzuxIv47qyvIDvPe6sff7551u1zooGzLay5IafYZay2X2SuXPL0g/WuHMHgkkVZlZZn8ujG7169TL1wBxkx/tgGzh+57D8gzvM/M7gTiOfN1uVeWepRWJGpNspRAtuirfffrvp/Pvvv2+WZWZmNjuxjcyJJ5641e1feuklcxlbsIj468gjj/SkpaV5KioqWr3O6aef7klOTvYUFhaa85s2bfJceOGFnl69enlSUlJMCy+227Ivp3fffde0veJ7smV7qHvuucfcNjU11bPHHnuYtmAtW3Oxrc/tt99uWnnxemwpxM8EH4fLAm3NZSstLfWkp6eb27zwwgtbXX7bbbd5dt11V09eXp653tChQ03bJrZs8qc1V1vtobxbc7Fdki9smcQ2SfbnnY/P9kXz589vdr1HHnnEtDrittl5550906ZN22ob+mrNRb///rvnmGOOMc+Rr/2QIUM8N9xwQ7Pr3HrrreY1cjqdW7XpCuY6tmXVqlWes88+26wH30edO3f2HHHEEZ4ffvih2fWWLFli2rUNGjTIPB9eb7/99vN8/vnnId2+bWGbq6eeesqz1157mRZU/PzwfXvGGWc0a9vFdnNclp+f78nKyjItrebNm7dVCzu7TZbd4m1b7Neebdba0tb9tmzNZfvf//7nGT9+vPl85OTkmM/Lyy+/3Ow6fI7HHnusp0uXLmYb8vnwd+uLL74wl7Pt2VVXXWVa4bHdF18L/pvbXSQWOfifSAfU0YB1at7dDFjX9+c//9m0CWo5YIF7sfYhNhsHsnCv19fhXxEREREJDZUZtGLMmDGmrohF8duqgeVhMB7CsesaRURERCQ8EjqYZe3fokWLmgWlrFtjrR5rv5iZZd891hAxuGXxPHt+sucl6whtHNDBUaEaASoiIiISXgldZjB16tSmGZe8sVULBzqwHQwHIzz33HOmgJ79MDkghyNyOVrXHh3LdjIMetnSRERERETCJ6GDWRERERGJbeozKyIiIiIxS8GsiIiIiMSshBsAxhpXNv9mw+62pv0UERERkchgFSwn+ODEVZwQpC0JF8wykOWUhyIiIiIS3TjdOmesa0vCBbPMyNobh5MciIiIiEh0KS0tNclHO25rS8IFs3ZpAQNZBbMiIiIi0cufklANABMRERGRmKVgVkRERERiloJZEREREYlZCmZFREREJGYpmBURERGRmKVgVkRERERiloJZEREREYlZCmZFREREJGYpmBURERGRmKVgVkRERERiloJZEREREYlZCmZFREREJGYpmBURERGRmKVgVkRERERiloJZEREREYlZCmZFREREJGYpmBURERGRttXXI1opmBURERER3zwe4KmngFGjgOJiRCMFsyIiIiKytbIy4M9/Bs45B5g7F3j0UUSjpEivgIiIiIhEmV9/BU48EVi4EHC5gH/+E7jqKkQjBbMiIiIisqWs4LHHgMsuA2pqgD59gFdeAcaPR7RSmYGIiIiIWBYtAi65xApkjzwSmDkzqgNZUmZWRERERCyDBwP33gvU1QGXXgo4HIh2CmZFREREErms4KGHgL32AkaPtpZdeCFiiYJZERERkURUVAScdRbw9ttWRpYlBZmZiDUKZkVEREQSzY8/AhMnAsuXAykpwMUXAxkZiEUaACYiIiKSSGUF99wD7LmnFcgOGgR8951VWhAD9bG+KDMrIiIikgjKy4FJk4D337fOs4/sk08COTmIZcrMioiIiCSCjAyr5VZqqtVLlv1jYzyQJWVmRUREROKV22212WIA63QCzz8PrFsHjBqFeBHRzOzkyZOxyy67IDs7GwUFBTj66KMxf/78Nm/z7LPPwuFwNDulpaWFbZ1FREREYsKGDcDhhwMXXbRlWbducRXIRjyY/eqrr3DBBRfghx9+wGeffYa6ujocfPDBqKioaPN2OTk5WLt2bdNpOQuYRURERMTy1VdW39hPPgFeeAFYuhTxKqJlBh9//PFWWVdmaKdPn46999671dsxG9u9e/cwrKGIiIhIDGloAG6/HfjHP6wSg2HDgNdeAwYMQLyKqgFgJSUl5m/nzp3bvF55eTn69euHPn364KijjsKcOXNavW5NTQ1KS0ubnURERETizrp1wCGHADfeaAWyp58O/PwzMGIE4lnUBLNutxuXXnop9thjD4xoY6MPGTIETz/9NN5991288MIL5nbjx4/HqlWrWq3Lzc3NbToxABYRERGJK243cOCBwBdfWF0L/vtf4JlnYnJGr0A5PB52z428888/Hx999BG++eYb9O7d2+/bsc522LBhmDRpEm699VafmVmebMzMMqBlFpi1tyIiIiJx4YMPgL//HXj1VWDoUMQyxmtMQvoTr0VFa64LL7wQ77//PqZNmxZQIEvJyckYM2YMFi1a5PPy1NRUcxIRERGJK2vWAIx/7HFGEyZYZQZJURHeJUaZAZPCDGTffvttTJkyBQPaUZzc0NCA2bNno0ePHiFZRxEREZGowy4F7FZw1FHWtLS2BAtkIx7Msi0X615feukl02t23bp15lRVVdV0nVNPPRXXXXdd0/lbbrkFn376KZYsWYIZM2bglFNOMa25zj777Ag9CxEREZEwqa8HGBcdeiiwcSPQv7+1LIFFNHx/9NFHzd9999232fJnnnkGp3MEHoAVK1bAyRkrGhUVFeGcc84xQW+nTp2w00474bvvvsPw4cPDvPYiIiIiYbRyJTBpEvDtt9b5v/0NuOceIMEnj4qaAWDRWFAsIiIiEjWDu049Fdi8mbNHAU89BZxwAuJVzA0AExEREZFtBLMMZHfe2epWMHCgNlcjBbMiIiIi0e7ee6362EsuYaumSK9NVImaSRNEREREpNE77wDHH29NT0usi736agWyPiiYFREREYkWnOiJ2ddjjgHefBP4z38ivUZRT2UGIiIiItFg8WJg4kRg+nTr/JVXAmecEem1inoKZkVEREQi7fXXAfbMLy0FOncGnnvOmtFLtkllBiIiIiKRNHkycOKJViC7xx7Ar78qkA2AglkRERGRSDriCCAjw5rZa+pUoE8fvR4BUJmBiIiISLgtWABsv73175EjgUWLgB499Dq0gzKzIiIiIuFSVQWcey6www7ADz9sWa5Att0UzIqIiIiEwx9/ALvuCjz5pNU/9qeftN2DQGUGIiIiIqH23/8Cf/sbUFkJdOsGvPgicMAB2u5BoMysiIiISKhUVACnn26dGMgygGW3AgWyQaNgVkRERCRUXnnFyso6ncCttwKffAJ0767tHUQqMxAREREJlTPPtGpjTz4Z2GcfbecQUGZWREREJFjKyoCrr7b+ksMBPP64AtkQUmZWREREJBh++82ayYs9ZNevt8oLJOSUmRURERHpCI8HeOwxYNw4K5Dt3dvqJSthocysiIiISHuVlFiB62uvbZma9tlngS5dtE3DRMGsiIiISHvMmQMcdRSweDGQlATceSdw2WVWnayEjYJZERERkfbIzwfKy4F+/YBXX7XKDCTsFMyKiIiI+KuqCkhPt/7Nmbw+/BAYMADo1EnbMEI0AExERETEHz/+CAwbZk2EYBs7VoFshCmYFREREdlWt4J77wX23BNYvtyqjXW7tc2ihIJZERERkdZs2gT86U/AFVcA9fXACScAU6da09NKVNArISIiIuLLd98BY8YA778PpKYCjz5qDfTKzdX2iiIaACYiIiLS0tKl1hS0zMYOHmz1kR09WtspCimYFREREWmJHQouuQRYu9aa3Ss7W9soSimYFREREaGvvrKC2L59re3BgV6sjdUkCFFNNbMiIiKS2BoagFtvBfbfHzjpJKCuzlrucimQjQHKzIqIiEjiWr8e+POfgS++sM5vv70VzCYnR3rNxE8KZkVERCQxTZkCnHyyFdBmZACPPAKcdlqk10oCpDIDERERSbyygptuAg480ApkR4wAfv5ZgWyMUjArIiIiiYVlBO+8Y83sdfbZ1jS1w4dHeq2knVRmICIiIoklLc3qGzt9ulVmIDFNwayIiIjEN058cMMNQGYmcP311rIhQ6yTxDwFsyIiIhK/Vq4EJk0Cvv3W6hk7caI1o5fEDdXMioiISHz64ANrCloGsjk5wMsvK5CNQwpmRUREJP4GeF11FXDEEcDmzcBOOwEzZgAnnhjpNZMQUJmBiIiIxA92KDjkEODLL63zF18M3HUXkJoa6TWTEFFmVkREROKHw2HVxeblAW+9Bfz73wpk45yCWREREYltNTXA4sVbzp97LjBvHnDMMZFcKwkTBbMiIiISu5YsAfbYAzjgAKCoaEt2tlu3SK+ZhImCWREREYlNb7wBjBljTX5QVgYsWBDpNZIIUDArIiIisaW6GrjgAuCEE4DSUisz++uvwLhxkV4ziQAFsyIiIhI7Fi4Edt8deOQR6/y111qdC/r0ifSaSYSoNZeIiIjEjhtvtLKw+fnA888Dhx4a6TWSCFMwKyIiIrHjoYesAV533w306hXptZEooDIDERERiV5//AHcdJM1GQJ16QK89JICWWmizKyIiIhEp+eeA84/H6isBAYNAk49NdJrJFFImVkRERGJLhUVwBlnAKedZgWy++8PHHxwpNdKopSCWREREYkev/8O7LIL8OyzgNMJ3HIL8OmnQPfukV4ziVIqMxAREZHo8PLLwFlnAVVVQI8eVm3svvtGeq0kyikzKyIiItGhoMCaEIElBWy/pUBW/KDMrIiIiES2PjYz0/r3AQcAX31lzejFEgMRP+idIiIiIuHHVluPPQYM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ytL2F+kABbMiIiKhNmsWMHKkVUbA6Wh/+smaAEFlBSIdpm4GIiIiodLQAPzjH8Do0cCjj25Z3qWLAlmRIFFmVkREJBTWrgX+/Gfgyy+t87//ru0sEgIKZkVERILts8+AU04BNmwAMjOBxx6zzotI0KnMQEREJFjq662JDw45xApk2aXgl18UyIqEkIJZERGRYA70uuMOwOMBzjsP+OEHYOhQbV+REFKZgYiISLCMHQvcfTfQsycwcaK2q0gYKDMrIiLSXnV1wN//Dvzxx5Zll12mQFYkjBTMioiItMeKFcA++wCTJwMnnmgFtiISdgpmRUREAvW//1m9Y7//3poEgb1kk5O1HUUiQMGsiIiIv2prrTKCo44CioqAXXYBZs4EjjtO21AkQjQATERExB8bNwITJgA//2ydZ1DLzgUpKdp+IhGkYFZERMQfnToBaWnW32efBf70J203kSigYFZERKQ1NTWAw2FlX5OSgJdftiZG6NdP20wkSqhmVkRExJdFi4DddweuuWbLsl69FMiKRBkFsyIiIi29+qo1AQIHd73wAlBYqG0kEqUUzIqIiNiqqqxpaE86CSgrA/baywpo8/O1jUSilIJZERERmjcPGDcOeOIJq072//4PmDIF6N1b20ckimkAmIiICAd6HXggsHo1UFBglRYcdJC2i0gMUGZWREQkNRW47z5gv/2AX39VICsSQxTMiohIYpozB5g2bcv5E04AvvgC6NEjkmslIgFSMCsiIonF4wGeecaaivb444G1a7dcxlpZEYkpCmZFRCRxlJcDp50GnHmm1blg9GjA5Yr0WolIByiYFRGRxDBrFrDzzsDzzwNOJ/DPfwIff2wN+BKRmKVuBiIiEv9lBU8+CVxyCVBdbc3ixWlp2UNWRGKeMrMiIhLfWAf77bdWIHvYYVa3AgWyInFDmVkREYnfjKw9oOvhh4Hx44FzzrFKDEQkbugTLSIi8RfEMnhlpwK321qWlWVNU6tAViTuKDMrIiLxo7jYyr6+8YZ1/u23geOOi/RaiUgIKZgVEZH48PPPwMSJwNKlQHIycNddwLHHRnqtRCQaywyef/557LHHHujZsyeWL19ult1///149913g71+IiIi2y4ruP9+YI89rEC2f39rwNell2oSBJEEEHAw++ijj+Lyyy/H4YcfjuLiYjQ0NJjleXl5JqAVEREJq4svBi67DKirszKxM2das3uJSEIIOJh98MEH8eSTT+L//u//4PKaNWXnnXfG7Nmzg71+IiIibTv1VGuA10MPWbWyeXnaYiIJJOCa2aVLl2LMmDFbLU9NTUVFRUWw1ktERMQ3dijgbF6cipaYhWXJW+fO2mIiCSjgzOyAAQPwKxtOt/Dxxx9j2LBhwVovERGRrRUWAkceCey2mzX5gU2BrEjCCjgzy3rZCy64ANXV1fB4PPjpp5/w8ssvY/LkyXjqqadCs5YiIiJffw1MmgSsXs3DgcD8+VuysyKSsAIOZs8++2ykp6fj+uuvR2VlJU4++WTT1eDf//43TjrppNCspYiIJHZZwR13ADfeCHDQ8fbbA6+/Duy4Y6TXTESigMPD9Go7MZgtLy9HQUEBYkVpaSlyc3NRUlKCnJycSK+OiIi0ZcMG4C9/AT791Dp/yilsq2MN+BKRuBVIvNauAWD19fUYPHgwMjIyzIkWLlyI5ORk9Gd/PxERkWB44QUrkE1Pt6aoPf109Y4VkY4NADv99NPx3XffbbX8xx9/NJeJiIgEDSc++NvfrNm9zjhDgayIdDyYnTlzppn9q6XddtvNZ5cDERERv61dC5x/PlBVZZ13Oq2M7A47aCOKSHDKDBwOB8rKyrZazpoGezYwERGRgH32mVUTyzrZpCTO0qONKCLBz8zuvffepg2Xd+DKf3PZnnvuGejdiYhIoquvB66/HjjkECuQHTkSuOCCSK+ViMRrZvbOO+80Ae2QIUOw1157mWVff/21GXU2ZcqUUKyjiIjEK/aMZe9Y9pClc88F7r/fGvAlIhKKzOzw4cMxa9YsnHjiidiwYYMpOTj11FMxb948jBgxIqD7mjZtGo488kjTp5blC++8806b1586daq5XsvTunXrAn0aIiISad9+a016wECWrbZefhl4/HEFsiIS2swsMfi8/fbb0VEVFRUYNWoUzjzzTBx77LF+327+/PnNeo7FUp9bERFp1LevNSHCmDHAq68Cgwdr04hIaIJZZmKZdXU6nebfbdkxgBlZDjvsMHMKFIPXvLy8gG8nIiIRVlIC5OZa/+7TB2B52pAhQFpapNdMROI5mB09erQ5lM8gkv/moX1fE4dxeTg6GnAdampqTID9j3/8w2erMBuvx5ONtb0iIhIB771nTXrwzDPAn/5kLRs1Si+FiIQ+mOWsX127dm36d6T06NEDjz32GHbeeWcToD711FPYd999zYQNY8eO9Xkbdlm4+eabw76uIiLSqLYWuO464N57rfOPPLIlmBUR6SCHx1eKtRV1dXU477zzcMMNN2DAgAHBXRGHA2+//TaOPvrogG63zz77oG/fvnj++ef9zsz26dPHr7l+RUSkg5gAOekk4KeftszodeedQEqKNq2ItIrxWm5url/xWkDdDJKTk/Hmm28imuy6665YtGhRq5enpqaajeB9EhGRMHjrLWtwFwNZjnNgx5r77lMgKyKRbc3FzOm2WmiFE6fQZfmBiIhEkZkzgeOOswZ87bYbv6yBo46K9FqJSBwKuDXX4MGDccstt+Dbb7/FTjvthMzMzGaXX3zxxX7fV3l5ebOsKutxGZx27tzZlA5cd911WL16NZ577jlz+f3332/KG3bYYQdUV1ebmllO1PDpp58G+jRERCSUmJE9/3yrf+w//8lDe9reIhL5mllqq1aWda9Llizx+744CcJ+++231fLTTjsNzz77LE4//XQsW7bMXI/uuusuPPHEEybAzcjIMG3AbrzxRp/3EYwaDBERCcAbbwCc1rx7d+s8f14cDm1CEQlYIPFawMFsrFMwKyISZFVVwGWXWbN37b8/wKNlLpc2s4iEJV4LqMzghx9+wHvvvYfa2loccMABOPTQQ9u/liIiEvvmzwdOPJGz61hZWNbHJlaOREQizO9g9o033sDEiRORnp5uuhrce++9uPPOO3HllVeGdg1FRCQ6vfgicN55nJscYC/yF14ADj440mslIgnG724GnHzgnHPOMeneoqIi3Hbbbbj99ttDu3YiIhJ9KiuBs88GTjnFCmT33dfqVqBAVkSiOZidP3++ycK6GuugrrjiCpSVlWHDhg2hXD8REYk2bjfw7bdWWcFNNwGffw707BnptRKRBOV3mUFlZWWzAtyUlBSkpaWZ9loFBQWhWj8REYkWdncCttt67TWAyYwDDoj0WolIggtoABj7umbxS6xRfX29aaGVn5/frj6zIiISA8rLgQsuAEaNAi6/3Fo2cmSk10pEJLDWXP379zd9ZNsSaJ/ZSFBrLhGRAMyebXUrmDcPSEsDli0DunXTJhSR2GvNxckLREQkQTDP8dRTPNwGVFdbNbEvv6xAVkRifzpbERGJc6WlVsutV16xzrOnOKcVZ/stEZEoo2BWRES2qKsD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ggULMHDgQFxyySXmPFt2RTN1MxCRNssKeMQpL886X1sLLFoEDB/e7r6vnOEvVLXE4X48EZFojNcCLjNg0MrJEn777Td06dKlafkxxxyDc845p31rLCISaRs3AqeeCpSVAV9+CSQnW4O9/AxkI1FLnDC1yyIiwQxmv/76a3z33XdI4Ze8l/79+2O1V6saEZGY8dVXwMkns14KSE8HZs4EGru1RHstcdzXLouIBLtmlr1kOeNXS6tWrUJ2dnagdyciEjn8Lrv1VmD//a1Adtgw4Kef2h3IiohIDASzBx98MO6///6m8xwAxoFfN910Ew4//PBgr5+ISGisWwcccghw441WrezppwM//wyMGKEtLiISzwPAVq5caQaA8WYLFy409bP8m5+fj2nTpqGgoADRTAPARMQ4+GDgs8+AjAzg0UetelkREYm5eC3gYNZuzfXqq6+aQWDMyo4dOxZ//vOfkc5asyinYFZEDE7LzWlpn34aGDpUG0VEJBGC2bq6OgwdOhTvv/8+hrG2LAYpmBVJUKyJnTrVGuhl49ef14QDIiIS5625kpOTUV1d3dH1ExEJr08+AU45Bdi8GejdG9h7b2u5AlkRkcQbAHbBBRfgzjvvNKUGIiJRjd9T110HHHooUFgI7Lgj0L17pNdKREQi2Wf2559/xhdffIFPP/0UI0eORGZm87m/33rrrWCun4hI+6xcCUyaBHz7rXX+b38D7rkHSEvTFhURSeRgNi8vD8cdd1xo1kZEJBg++MDqTsCyAtZaPfUUcMIJ2rYiInEo4GD2mWeeCdqDs5XX3XffjenTp2Pt2rV4++23cfTRR7d5m6lTp+Lyyy/HnDlz0KdPH1x//fU4nf0hRURsK1ZYgexOOwGvvgoMGqRtIyKS6DWznPmLtbJ77LEHdtllF1x77bWoqqrq0INXVFRg1KhRePjhh/26/tKlSzFhwgTst99++PXXX3HppZfi7LPPxicc3CEiic27Mctf/8o9b6vEQIGsiEhc87s116233op//OMfOPDAA00/WQaQkyZNwtPs0RiMFXE4tpmZveaaa/DBBx/g999/b1p20kknobi4GB9//LFfj6PWXCJx6J13rGlpv/iCtVCRXhsREemgQOI1vzOzzz33HB555BETxL7zzjt477338OKLL5qMbbh8//33Jpj2dsghh5jlrampqTEbxPsk4eN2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g8BEREREEknEg1m22tq4cSNuvPFGM4iLLbY+/vjjpkFeK1asMB0ObOPHjze9Za+//nr8/e9/N5MmsJNBtPSY9VVywGxrWxlXEREREYnRPrPhFo4+syIiIiISnnhtS8pTRERERCTGKJgVERERkZilYFZEREREYpaCWRERERGJWQpmRURERCRmKZgVERERkZilYFZEREREYpaCWRERERGJWQpmRURERCRmKZgVERERkZilYFZEREREYpaCWRERERGJWQpmRURERCRmJSHBeDwe87e0tDTSqyIiIiIiPthxmh23tSXhgtmysjLzt0+fPpFeFRERERHZRtyWm5vb1lXg8PgT8sYRt9uNNWvWIDs7Gw6HIyx7FgycV65ciZycnJA/nnScXrPYotcrtuj1ij16zWJLaZzEHQxPGcj27NkTTmfbVbEJl5nlBundu3fYH5dvqFh+UyUivWaxRa9XbNHrFXv0msWWnDiIO7aVkbVpAJiIiIiIxCwFsyIiIiISsxTMhlhqaipuuukm81dig16z2KLXK7bo9Yo9es1iS2oCxh0JNwBMREREROKHMrMiIiIiErMUzIqIiIhIzFIwKyIiIiIxS8GsiIiIiMQsBbNB8PDDD6N///5IS0vDuHHj8NNPP7V5/ddffx1Dhw411x85ciQ+/PDDYKyGhOD1evbZZ81Mcd4n3k7CZ9q0aTjyyCPNLDDc/u+88842bzN16lSMHTvWjObdbrvtzOso0fl68bVq+Rnjad26dXrJwmDy5MnYZZddzKyYBQUFOProozF//vxt3k6/Y7Hzej2bAL9jCmY76NVXX8Xll19u2mDMmDEDo0aNwiGHHIINGzb4vP53332HSZMm4ayzzsLMmTPNG5Gn33//vaOrIiF4vYgzqKxdu7bptHz5cm3rMKqoqDCvE3dC/LF06VJMmDAB++23H3799VdceumlOPvss/HJJ5+EfF0l8NfLxh9k788Zf6gl9L766itccMEF+OGHH/DZZ5+hrq4OBx98sHkdW6Pfsdh6vRLid4ytuaT9dt11V88FF1zQdL6hocHTs2dPz+TJk31e/8QTT/RMmDCh2bJx48Z5zjvvPL0MUfh6PfPMM57c3Fy9NlGCX1lvv/12m9e5+uqrPTvssEOzZRMnTvQccsghIV47ac/r9eWXX5rrFRUVaQNGgQ0bNpjX46uvvmr1Ovodi63X65kE+B1TZrYDamtrMX36dBx44IFNy5xOpzn//fff+7wNl3tfn5gZbO36EtnXi8rLy9GvXz/06dMHRx11FObMmaOXJYrpMxabRo8ejR49euCggw7Ct99+G+nVSVglJSXmb+fOnVu9jj5jsfV6JcLvmILZDigsLERDQwO6devWbDnPt1bvxeWBXF8i+3oNGTIETz/9NN5991288MILcLvdGD9+PFatWqWXJkq19hkrLS1FVVVVxNZLfGMA+9hjj+HNN980J/7Y7rvvvqYMSMKL328sy9ljjz0wYsSIVq+n37HYer2GJMDvWFKkV0Akmu2+++7mZOMXwLBhw/D444/j1ltvjei6icQD/tDy5P0ZW7x4Me677z48//zzEV23RMNaTI7f+OabbyK9KhLE12v3BPgdU2a2A/Lz8+FyubB+/fpmy3m+e/fuPm/D5YFcXyL7erWUnJyMMWPGYNGiRXppolRrnzEOgEhPT4/Yeon/dt11V33GwuzCCy/E+++/jy+//BK9e/du87r6HYut1ysRfscUzHZASkoKdtppJ3zxxRdNy5i+53nvvSBvXO59feKIxNauL5F9vVpimcLs2bPNoVGJTvqMxT52odBnLDw4To+B0dtvv40pU6ZgwIAB27yNPmOx9XolxO9YpEegxbpXXnnFk5qa6nn22Wc9c+fO9Zx77rmevLw8z7p168zlf/nLXzzXXntt0/W//fZbT1JSkudf//qX548//vDcdNNNnuTkZM/s2bMj+CwSR6Cv18033+z55JNPPIsXL/ZMnz7dc9JJJ3nS0tI8c+bMieCzSCxlZWWemTNnmhO/su69917z7+XLl5vL+XrxdbMtWbLEk5GR4bnqqqvMZ+zhhx/2uFwuz8cffxzBZ5E4An297rvvPs8777zjWbhwofkevOSSSzxOp9Pz+eefR/BZJI7zzz/fjHSfOnWqZ+3atU2nysrKpuvodyy2X6+bE+B3TMFsEDz44IOevn37elJSUkzrpx9++KHpsn322cdz2mmnNbv+a6+95tl+++3N9dlC6IMPPgjGakgIXq9LL7206brdunXzHH744Z4ZM2ZoW4eR3bqp5cl+nfiXr1vL24wePdq8bgMHDjStaSQ6X68777zTM2jQIPPj2rlzZ8++++7rmTJlil6uMPH1WvHk/ZnR71hsv16XJsDvmIP/iXR2WERERESkPVQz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",
      "text/plain": [
       "<Figure size 800x600 with 1 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "import matplotlib.pyplot as plt\n",
    "\n",
    "plt.figure(figsize=(8,6))\n",
    "\n",
    "plt.scatter(y_test, y_pred_best, alpha=0.6)\n",
    "\n",
    "plt.plot(\n",
    "    [y_test.min(), y_test.max()],\n",
    "    [y_test.min(), y_test.max()],\n",
    "    'r--'\n",
    ")\n",
    "\n",
    "plt.xlabel(\"Actual Price\")\n",
    "plt.ylabel(\"Predicted Price\")\n",
    "plt.title(\"Actual vs Predicted Used Car Prices\")\n",
    "\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "5835ae2f-55e8-4a4a-ab92-8137ed8d46ff",
   "metadata": {},
   "source": [
    "## Interpretation \n",
    "\n",
    "The scatter plot compares the actual selling prices with the predicted prices. Points located close to the diagonal line indicate accurate predictions, while points further away represent larger prediction errors. Overall, the model demonstrates its ability to predict vehicle prices with reasonable accuracy."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "491da9b9-e9f7-4947-95d2-638442dfbdb7",
   "metadata": {},
   "source": [
    "# Feature Inportance \n",
    "\n",
    "Feature importance was examined to identify the variables that contributed most to predicting the selling price of a used car."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "c3614a72-a10d-45ce-ba35-d2eb04003754",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "Feature",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "Importance",
         "rawType": "float64",
         "type": "float"
        }
       ],
       "ref": "15cd0ef2-2ba0-4114-9406-153893f677d8",
       "rows": [
        [
         "2",
         "kmDriven",
         "0.11865533736297186"
        ],
        [
         "1",
         "Age",
         "0.1147071424663767"
        ],
        [
         "188",
         "model_G Class",
         "0.05384441180010136"
        ],
        [
         "448",
         "Transmission_Manual",
         "0.052362856794679856"
        ],
        [
         "30",
         "Brand_Mercedes-Benz",
         "0.04693351653030654"
        ],
        [
         "24",
         "Brand_Land Rover",
         "0.035499469000148144"
        ],
        [
         "295",
         "model_Phantom Series II",
         "0.035425946733539854"
        ],
        [
         "0",
         "Year",
         "0.03194403117679272"
        ],
        [
         "23",
         "Brand_Lamborghini",
         "0.028933539436061712"
        ],
        [
         "37",
         "Brand_Rolls-Royce",
         "0.02852945967621402"
        ]
       ],
       "shape": {
        "columns": 2,
        "rows": 10
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>Feature</th>\n",
       "      <th>Importance</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>kmDriven</td>\n",
       "      <td>0.118655</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>Age</td>\n",
       "      <td>0.114707</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>188</th>\n",
       "      <td>model_G Class</td>\n",
       "      <td>0.053844</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>448</th>\n",
       "      <td>Transmission_Manual</td>\n",
       "      <td>0.052363</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>30</th>\n",
       "      <td>Brand_Mercedes-Benz</td>\n",
       "      <td>0.046934</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>24</th>\n",
       "      <td>Brand_Land Rover</td>\n",
       "      <td>0.035499</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>295</th>\n",
       "      <td>model_Phantom Series II</td>\n",
       "      <td>0.035426</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>Year</td>\n",
       "      <td>0.031944</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>23</th>\n",
       "      <td>Brand_Lamborghini</td>\n",
       "      <td>0.028934</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>37</th>\n",
       "      <td>Brand_Rolls-Royce</td>\n",
       "      <td>0.028529</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "                     Feature  Importance\n",
       "2                   kmDriven    0.118655\n",
       "1                        Age    0.114707\n",
       "188            model_G Class    0.053844\n",
       "448      Transmission_Manual    0.052363\n",
       "30       Brand_Mercedes-Benz    0.046934\n",
       "24          Brand_Land Rover    0.035499\n",
       "295  model_Phantom Series II    0.035426\n",
       "0                       Year    0.031944\n",
       "23         Brand_Lamborghini    0.028934\n",
       "37         Brand_Rolls-Royce    0.028529"
      ]
     },
     "execution_count": 50,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "import pandas as pd\n",
    "\n",
    "feature_importance = pd.DataFrame({\n",
    "    \"Feature\": X.columns,\n",
    "    \"Importance\": best_rf.feature_importances_\n",
    "})\n",
    "\n",
    "feature_importance = feature_importance.sort_values(\n",
    "    by=\"Importance\",\n",
    "    ascending=False\n",
    ")\n",
    "\n",
    "feature_importance.head(10)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "451b8222-b930-441d-a0ed-4fb76f724526",
   "metadata": {},
   "source": [
    "# Overfitting and Underfitting\n",
    "\n",
    "A common approach is to compare the model's performance on the training and testing data."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "848c1a11-9a3c-479b-9950-f41d210402ed",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Training R²: 0.8659513277353474\n",
      "Testing R²: 0.42229840040744715\n"
     ]
    }
   ],
   "source": [
    "train_r2 = best_rf.score(X_train, y_train)\n",
    "test_r2 = best_rf.score(X_test, y_test)\n",
    "\n",
    "print(\"Training R²:\", train_r2)\n",
    "print(\"Testing R²:\", test_r2)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "148b6778",
   "metadata": {},
   "source": [
    "# Insights from EDA and Model Performance\n",
    "\n",
    "Exploratory Data Analysis showed that the dataset contained both numerical and categorical variables that required preprocessing before model training. Missing values were handled, categorical variables were encoded using one-hot encoding, and new date-related features (PostedYear, PostedMonth, and PostedDay) were created from the PostedDate column.\n",
    "\n",
    "Two regression models were trained and evaluated: Linear Regression and Random Forest Regressor. The Random Forest model achieved a lower MAE (425,805.57) and RMSE (1,250,517) than the Linear Regression model, indicating slightly more accurate predictions. It also achieved a marginally higher R² score (0.396) compared to Linear Regression (0.393), suggesting it explained slightly more of the variation in used car prices."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "099cc928",
   "metadata": {},
   "source": [
    "# Error Analysis\n",
    "\n",
    "Although the Random Forest model performed slightly better than the Linear Regression model, the prediction errors remained relatively high. This is likely because the dataset does not include important factors that influence used car prices, such as vehicle condition, accident history, service records, optional features, and regional market demand. Including these variables could improve the model's predictive performance."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "f8ec758a-62d8-4d90-b423-2dd43509c6b5",
   "metadata": {},
   "source": [
    "# Final Conclusion\n",
    "\n",
    "The objective of this project was to develop a machine learning model capable of predicting used car prices based on vehicle and listing characteristics. Data cleaning, preprocessing, feature engineering, and feature selection were performed to prepare the dataset for modelling.\n",
    "\n",
    "Two regression models were developed: Linear Regression as the baseline model and Random Forest Regressor as the improved model. Their performance was evaluated using MAE, MSE, RMSE, R² score, and cross-validation. Hyperparameter tuning using GridSearchCV was applied to the Random Forest model to optimise its performance.\n",
    "\n",
    "Based on the evaluation metrics, the best-performing model was selected as the final model for predicting used car prices. The results demonstrate that machine learning can effectively estimate vehicle prices when trained on relevant vehicle attributes."
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.14"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}

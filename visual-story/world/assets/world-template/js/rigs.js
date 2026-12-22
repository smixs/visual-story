// made by cut-layers.py: parts of puppets and their joints
export const RIGS = {
 "guide": {
  "w": 600,
  "h": 800,
  "parts": [
   {
    "key": "hand",
    "img": "guide_hand",
    "box": [
     458,
     176,
     82,
     176
    ],
    "pivot": [
     480,
     330
    ],
    "parent": "arm"
   },
   {
    "key": "arm",
    "img": "guide_arm",
    "box": [
     359,
     304,
     147,
     162
    ],
    "pivot": [
     385,
     440
    ]
   },
   {
    "key": "body",
    "img": "guide_body",
    "box": [
     201,
     376,
     198,
     408
    ],
    "pivot": [
     300,
     760
    ]
   },
   {
    "key": "head",
    "img": "guide_head",
    "box": [
     196,
     146,
     208,
     268
    ],
    "pivot": [
     300,
     385
    ],
    "grid": 8
   },
   {
    "key": "blink",
    "img": "guide_blink",
    "box": [
     250,
     224,
     112,
     52
    ],
    "pivot": [
     300,
     385
    ],
    "parent": "head"
   }
  ]
 }
};

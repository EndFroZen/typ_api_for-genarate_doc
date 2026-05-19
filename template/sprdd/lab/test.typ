#set page(
  width: 21cm,
  height: auto,
  margin: (top: 0.25cm, bottom: 0.25cm, left: 1cm, right: 1cm),
)
#set text(font: ("TH Sarabun New", "TH SarabunPSK", "Arial"), size: 12pt)
#set par(leading: 0.6em)


#grid(
  columns: (1fr, 2fr, 1.5fr),
  align: (left, center, right),

  [
    #align(center)[
      #stack(
        dir: ttb,
        spacing: 8pt,
        image("sswlogo.png", width: 1.8cm),
        align(center)[
          #set text(size: 12pt)
          *โรงพยาบาลศรีสังวรสุโขทัย* \
          *กระทรวงสาธารณสุข*
        ],
      )
    ]

  ],

  [


    #box(
      height: 40pt,
      width: 100%,
      inset: 0pt,
    )[
      #align(bottom + center)[
        #block(breakable: false)[
          #text(size: 21pt, weight: "bold")[
            ใบรายงานตรวจทางห้องปฏิบัติการ OPD
          ]
        ]
      ]
    ]
    #grid(
      columns: (2fr, 1fr),
      align: (left, right),
      [#text(size: 12pt)[*ชื่อผู้ป่วย :* ฟไกกกกกกกกกกกก]], [#text(size: 12pt)[*สิทธิ :* WEL ในเขต]],
    )
    #v(-8pt)
    #grid(
      columns: (1fr, 2fr),
      align: (left, right),
      [#text(size: 12pt)[*HN :* 0000506]], [#text(size: 12pt)[*Request Doctor :* น.ส. จิราพรรณ คู่สกุล]],
    )
    #v(-8pt)
    #grid(
      columns: (1fr, 2fr),
      align: (left, right),
      [#text(size: 12pt)[*อายุ :* 61 ปี 1 เดือน 28 วัน]], [#text(size: 12pt)[*Request Date :* 08/05/2569 08:00 น.]],
    )
  ],
  [
    #rect(
      width: 100%,
      height: 40pt,
      stroke: black,
    )
    #align(right)[
      #text(size: 12pt)[*SEPSIS ปลอดภัยร่วมใส่ในการดูแล*]
    ]
  ],
)

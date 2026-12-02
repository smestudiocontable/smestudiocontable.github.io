var fecha = new Array();
var tasa = new Array();
var tasasRes = [];
fecha[1] = '01/01/1901'; tasa[1] = 2;
fecha[2] = '24/07/1990'; tasa[2] = 1.5;
fecha[3] = '29/08/1990'; tasa[3] = 1.5;
fecha[4] = '10/09/1990'; tasa[4] = 15;
fecha[5] = '02/04/1991'; tasa[5] = 7;
fecha[6] = '31/08/1991'; tasa[6] = 4;
fecha[7] = '01/12/1991'; tasa[7] = 3;
fecha[8] = '01/12/1996'; tasa[8] = 2;
fecha[9] = '03/04/1998'; tasa[9] = 2;
fecha[10] = '01/10/1998'; tasa[10] = 3;
fecha[11] = '01/07/2002'; tasa[11] = 4;
fecha[12] = '01/02/2003'; tasa[12] = 3;
fecha[13] = '01/06/2004'; tasa[13] = 2;
fecha[14] = '01/09/2004'; tasa[14] = 1.5;
fecha[15] = '01/07/2006'; tasa[15] = 2;
fecha[16] = '01/01/2011'; tasa[16] = 3;
fecha[17] = '01/03/2019'; tasa[17] = 4.5;
fecha[18] = '01/04/2019'; tasa[18] = 3.76;
fecha[19] = '01/07/2019'; tasa[19] = 4.73;
fecha[20] = '01/08/2019'; tasa[20] = 4.73;
fecha[21] = '01/10/2019'; tasa[21] = 5.34;
fecha[22] = '01/01/2020'; tasa[22] = 3.6;
fecha[23] = '01/04/2020'; tasa[23] = 2.5;
fecha[24] = '01/07/2020'; tasa[24] = 2.76;
fecha[25] = '01/10/2020'; tasa[25] = 3.02;
fecha[26] = '01/01/2021'; tasa[26] = 3.35;
fecha[27] = '01/04/2021'; tasa[27] = 3.35;
fecha[28] = '01/07/2021'; tasa[28] = 3.35;
fecha[29] = '01/10/2021'; tasa[29] = 3.35;
fecha[30] = '01/01/2022'; tasa[30] = 3.35;
fecha[31] = '01/04/2022'; tasa[31] = 3.72;
fecha[32] = '01/07/2022'; tasa[32] = 4.25;
fecha[33] = '01/09/2022'; tasa[33] = 5.91;
fecha[34] = '01/02/2024'; tasa[34] = 15.27;
fecha[35] = '01/04/2024'; tasa[35] = 12.07;
fecha[36] = '01/06/2024'; tasa[36] = 6.41;
fecha[37] = '01/08/2024'; tasa[37] = 6.41;
fecha[38] = '01/10/2024'; tasa[38] = 6.41;
fecha[39] = '01/12/2024'; tasa[39] = 7.47;
fecha[40] = '01/02/2025'; tasa[40] = 7.26;
fecha[41] = '01/03/2025'; tasa[41] = 4;
fecha[42] = '01/07/2025'; tasa[42] = 2.75;
for (i = 1; i < fecha.length; i++)
{
tasasRes.push({
f: sTOd(fecha[i]),
t: tasa[i]
});
}
 var x, y = fecha.length;
 for (x = 1; x < y; x++) { 
   tdes[x] = sTOd(fecha[x]);
   if (x > 1){
    thas[x - 1] = diaMenos(tdes[x]);
    tdes[x] = thas[x - 1];
   }
 }
 thas[y - 1] = sTOd(fmax);

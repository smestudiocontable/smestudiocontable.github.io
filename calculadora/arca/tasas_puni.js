var fecha = new Array();
var tasa = new Array();
var tasasPun = [];
fecha[1] = '01/01/1901'; tasa[1] = 3;
fecha[2] = '24/07/1990'; tasa[2] = 3;
fecha[3] = '29/08/1990'; tasa[3] = 2.25;
fecha[4] = '10/09/1990'; tasa[4] = 20;
fecha[5] = '02/04/1991'; tasa[5] = 10.5;
fecha[6] = '31/08/1991'; tasa[6] = 6;
fecha[7] = '01/12/1991'; tasa[7] = 4.5;
fecha[8] = '01/12/1996'; tasa[8] = 3;
fecha[9] = '03/04/1998'; tasa[9] = 3;
fecha[10] = '01/10/1998'; tasa[10] = 4;
fecha[11] = '01/07/2002'; tasa[11] = 6;
fecha[12] = '01/02/2003'; tasa[12] = 4;
fecha[13] = '01/06/2004'; tasa[13] = 3;
fecha[14] = '01/09/2004'; tasa[14] = 2.5;
fecha[15] = '01/07/2006'; tasa[15] = 3;
fecha[16] = '01/01/2011'; tasa[16] = 4;
fecha[17] = '01/03/2019'; tasa[17] = 5.6;
fecha[18] = '01/04/2019'; tasa[18] = 4.61;
fecha[19] = '01/07/2019'; tasa[19] = 5.76;
fecha[20] = '01/08/2019'; tasa[20] = 5.76;
fecha[21] = '01/10/2019'; tasa[21] = 6.49;
fecha[22] = '01/01/2020'; tasa[22] = 4.41;
fecha[23] = '01/04/2020'; tasa[23] = 3.08;
fecha[24] = '01/07/2020'; tasa[24] = 3.39;
fecha[25] = '01/10/2020'; tasa[25] = 3.71;
fecha[26] = '01/01/2021'; tasa[26] = 4.11;
fecha[27] = '01/04/2021'; tasa[27] = 4.11;
fecha[28] = '01/07/2021'; tasa[28] = 4.11;
fecha[29] = '01/10/2021'; tasa[29] = 4.11;
fecha[30] = '01/01/2022'; tasa[30] = 4.11;
fecha[31] = '01/04/2022'; tasa[31] = 4.56;
fecha[32] = '01/07/2022'; tasa[32] = 5.19;
fecha[33] = '01/09/2022'; tasa[33] = 7.37;
fecha[34] = '01/02/2024'; tasa[34] = 17.62;
fecha[35] = '01/04/2024'; tasa[35] = 13.93;
fecha[36] = '01/06/2024'; tasa[36] = 7.39;
fecha[37] = '01/08/2024'; tasa[37] = 7.39;
fecha[38] = '01/10/2024'; tasa[38] = 7.39;
fecha[39] = '01/12/2024'; tasa[39] = 8.62;
fecha[40] = '01/02/2025'; tasa[40] = 8.38;
fecha[41] = '01/03/2025'; tasa[41] = 5;
fecha[42] = '01/07/2025'; tasa[42] = 3.5;
for (i = 1; i < fecha.length; i++)
{
tasasPun.push({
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

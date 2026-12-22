function propio_2_6()
  % Ejemplo propio 2.6 (apuntes del capítulo 2, sección 2.7): un puente con una delta.
  % Delta a-c-d (20, 50, 30 Ω) a estrella; caminos n-c-b y n-d-b en paralelo; icd con las tensiones de c y d.
  % Resultado de los apuntes: Ran = 10, Rcn = 6, Rdn = 15, Rab = 20 Ω, i = 5 A, icd = 0.75 A.
  r_ac = 20; r_ad = 50; r_cd = 30; r_cb = 14; r_db = 5;
  suma = r_ac + r_ad + r_cd;
  r_an = r_ac * r_ad / suma;
  r_cn = r_ac * r_cd / suma;
  r_dn = r_ad * r_cd / suma;
  por_c = r_cn + r_cb; por_d = r_dn + r_db;
  rab = r_an + por_c * por_d / (por_c + por_d);
  i = 100 / rab;
  i_c = i * por_d / (por_c + por_d);
  vc = i_c * r_cb; vd = (i - i_c) * r_db;
  printf('Ran = %.6g Ω\n', r_an);
  printf('Rcn = %.6g Ω\n', r_cn);
  printf('Rdn = %.6g Ω\n', r_dn);
  printf('Rab = %.6g Ω\n', rab);
  printf('i = %.6g A\n', i);
  printf('icd = %.6g A\n', (vc - vd) / r_cd);
end

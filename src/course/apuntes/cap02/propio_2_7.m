function propio_2_7()
  % Ejemplo propio 2.7 (apuntes del capítulo 2, sección 2.8): caída de tensión en un alimentador.
  % Diez lámparas de 100 W y 220 V (RL = 220^2/100) tras un alimentador de 1 Ω, en paralelo y en serie.
  % Resultado de los apuntes: I = 4.453 A, VL = 215.55 V, 95.99 W por lámpara, 19.83 W en el alimentador;
  % en serie, 45.45 mA, 22.0 V y 1.0 W por lámpara.
  v = 220; r_alim = 1; n = 10;
  r_l = 220^2 / 100;
  r_par = r_l / n;
  corriente = v / (r_par + r_alim);
  v_l = corriente * r_par;
  i_serie = v / (n * r_l + r_alim);
  printf('RL = %.6g Ω\n', r_l);
  printf('I = %.6g A\n', corriente);
  printf('VL = %.6g V\n', v_l);
  printf('p por lámpara = %.6g W\n', v_l^2 / r_l);
  printf('pérdida en el alimentador = %.6g W\n', corriente^2 * r_alim);
  printf('I en serie = %.6g mA\n', i_serie * 1e3);
  printf('V por lámpara en serie = %.6g V\n', i_serie * r_l);
  printf('p por lámpara en serie = %.6g W\n', i_serie^2 * r_l);
end

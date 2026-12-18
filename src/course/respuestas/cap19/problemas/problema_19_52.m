function problema_19_52()
  % Problema 19.52 (Alexander y Sadiku, 3.ª ed., sección 19.6): parámetros h y de transmisión de una T de resistores.
  % Figura 19.106.
  printf('a) h11 = %s Ω\n', '$R_1 + \frac{R_2 R_3}{R_2 + R_3}$');
  printf('a) h12, h21 = %s\n', '$\pm\frac{R_2}{R_2 + R_3}$');
  printf('a) h22 = %s S\n', '$\frac{1}{R_2 + R_3}$');
  printf('b) A, B, C, D = %s\n', '$1 + \frac{R_1}{R_2},\ R_3 + \frac{R_1}{R_2}(R_2 + R_3),\ \frac{1}{R_2},\ 1 + \frac{R_3}{R_2}$');
end

function propio_2_1()
  % Ejemplo propio 2.1 (apuntes del capítulo 2, sección 2.2): un calentador y su cable.
  % Calentador de 1500 W y 220 V (R = v^2/p) y alargue de cobre de 2 x 25 m y 1.5 mm^2 (Rc = rho l/A).
  % Resultado de los apuntes: R = 32.27 Ω, i = 6.818 A, G = 30.99 mS, Rc = 0.5733 Ω, caída 3.909 V,
  % pérdida 26.65 W; en serie, i = 6.699 A, pérdida 25.73 W, 216.2 V y 1448 W en el calentador.
  v = 220; p = 1500;                        % V, W
  rho = 1.72e-8; largo = 2 * 25; seccion = 1.5e-6;   % Ω·m, m, m^2
  r = v^2 / p;
  i = p / v;
  r_c = rho * largo / seccion;
  i_serie = v / (r + r_c);
  printf('R = %.6g Ω\n', r);
  printf('i = %.6g A\n', i);
  printf('G = %.6g mS\n', 1 / r * 1e3);
  printf('Rc = %.6g Ω\n', r_c);
  printf('caída aproximada = %.6g V\n', i * r_c);
  printf('pérdida aproximada = %.6g W\n', i^2 * r_c);
  printf('i en serie = %.6g A\n', i_serie);
  printf('pérdida en serie = %.6g W\n', i_serie^2 * r_c);
  printf('v del calentador = %.6g V\n', i_serie * r);
  printf('p del calentador = %.6g W\n', i_serie^2 * r);
end

function problema_de_practica_7_20()
  % Problema de práctica 7.20 (Alexander y Sadiku, 3.ª ed., sección 7.9, p. 296): la carga y la energía de un flash.
  % 2 mF a 80 V; descarga en 0.8 ms; recarga con 5 mA constantes.
  % Respuesta del libro: a) 0.16 C, b) 6.4 J, c) 200 A, d) 8 kW, e) 32 s.
  C = 2e-3; V = 80; t_flash = 0.8e-3; I_carga = 5e-3;
  q = C * V;
  w = 0.5 * C * V^2;
  printf('a) q = %.6g C\n', q);
  printf('b) w = %.6g J\n', w);
  printf('c) i media = %.6g A\n', q / t_flash);
  printf('d) p media = %.6g kW\n', w / t_flash / 1e3);
  printf('e) t de recarga = %.6g s\n', q / I_carga);
end

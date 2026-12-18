function ejemplo_7_20()
  % Ejemplo 7.20 (Alexander y Sadiku, 3.ª ed., sección 7.9, p. 296): unidad de flash.
  % Respuesta del libro: a) 40 mA; b) 60 s; c) 20 A; d) 57.6 J; e) 480 W.
  Vs = 240; R1 = 6e3; R2 = 12; C = 2000e-6;
  w = 0.5 * C * Vs^2;
  t_descarga = 5 * R2 * C;
  printf('a) i carga máx = %.6g mA\n', Vs / R1 * 1e3);
  printf('b) t carga = %.6g s\n', 5 * R1 * C);
  printf('c) i descarga máx = %.6g A\n', Vs / R2);
  printf('d) w = %.6g J\n', w);
  printf('e) p media = %.6g W\n', w / t_descarga);
end

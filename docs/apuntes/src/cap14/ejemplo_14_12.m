function ejemplo_14_12()
  % Ejemplo 14.12 (Alexander y Sadiku, 3.ª ed., sección 14.8, pp. 646–647): diseño de un pasabajas activo.
  % H(s) = −(Rf/Ri)/(1 + sRfCf): 1/(RfCf) = 2π·500 y Rf/Ri = 4, con Cf = 0.2 µF elegido.
  % Respuesta del libro: Rf = 1.59 kΩ y Ri = 397.5 Ω; con 1.6 kΩ y 400 Ω, H(0) = −4.
  Cf = 0.2e-6;
  Rf = 1 / (2 * pi * 500 * Cf);
  Rf_normal = 1.6e3;   % los valores con que el libro forma el circuito
  Ri_normal = 400;
  printf('Rf = %.6g kΩ\n', Rf / 1e3);
  printf('Ri = %.6g Ω\n', Rf / 4);
  printf('H(0) = %.6g\n', -Rf_normal / Ri_normal);
end

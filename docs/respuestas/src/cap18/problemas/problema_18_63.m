function problema_18_63()
  % Problema 18.63 (Alexander y Sadiku, 3.ª ed., sección 18.7): estaciones de AM en la banda.
  % Estaciones de AM entre 540 y 1600 kHz.
  % Planteo: Cada estación ocupa 10 kHz (dos laterales de 5 kHz, la separación de portadoras de la sección 18.7.1):
  % (1600 − 540)/10 = 106.
  f_min = 540; f_max = 1600;   % kHz
  ancho = 10;                  % kHz por estación
  printf('estaciones = %.6g\n', round((f_max - f_min) / ancho));
end

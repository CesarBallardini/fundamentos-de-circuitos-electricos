function problema_18_64()
  % Problema 18.64 (Alexander y Sadiku, 3.ª ed., sección 18.7): estaciones de FM en la banda.
  % Estaciones de FM entre 88 y 108 MHz, separadas 200 kHz.
  % Planteo: (108 − 88) MHz / 200 kHz = 100.
  f_min = 88e3; f_max = 108e3;   % kHz
  separacion = 200;              % kHz
  printf('estaciones = %.6g\n', round((f_max - f_min) / separacion));
end

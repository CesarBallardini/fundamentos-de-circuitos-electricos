function problema_18_66()
  % Problema 18.66 (Alexander y Sadiku, 3.ª ed., sección 18.7): período de muestreo de una señal de TV.
  % Señal de TV limitada a 4.5 MHz.
  % Planteo: fs ≥ 2W = 9 MHz, así que Ts ≤ 1/(9 MHz) = 111.1 ns.
  W = 4.5e6;   % Hz, ancho de banda de la señal
  printf('período máximo de muestreo = %.6g s\n', 1 / (2 * W));
end

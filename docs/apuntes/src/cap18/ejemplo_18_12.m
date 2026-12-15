function ejemplo_18_12()
  % Ejemplo 18.12 (Alexander y Sadiku, 3.ª ed., sección 18.7, p. 839): muestreo de una señal telefónica.
  % Señal limitada a W = 5 kHz, muestreada un 60 % por encima de la razón de Nyquist 2W.
  % Respuesta del libro: 2W = 10 kHz y fs = 16 kHz.
  W = 5;   % kHz
  nyquist = 2 * W;
  printf('razón de Nyquist = %.6g kHz\n', nyquist);
  printf('fs = %.6g kHz\n', 1.6 * nyquist);
end

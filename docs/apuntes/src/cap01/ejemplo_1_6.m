function ejemplo_1_6()
  % Ejemplo 1.6 (Alexander y Sadiku, 3.ª ed., sección 1.5, p. 13): la energía de una lámpara.
  % w = p Δt, en kJ (tiempo en segundos) y en Wh (tiempo en horas).
  % Respuesta del libro: w = 720 kJ = 200 Wh.
  p = 100;     % W
  horas = 2;   % h
  printf('w = %.6g kJ\n', p * horas * 3600 / 1e3);
  printf('w (en Wh) = %.6g Wh\n', p * horas);
end

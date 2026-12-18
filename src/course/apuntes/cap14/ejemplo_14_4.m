function ejemplo_14_4()
  % Ejemplo 14.4 (Alexander y Sadiku, 3.ª ed., sección 14.4, pp. 625–626): diagrama de Bode con un polo doble.
  % Forma estándar H = 0.4(1 + jω/10)/(jω(1 + jω/5)²).
  % Respuesta del libro: K = 0.4; esquinas en 5 y 10; pendientes −20, −60 y −40 dB/década; fase de −90° a −180°.
  cero = 10;
  polo_doble = 5;
  K = cero / polo_doble^2;
  printf('K = %.6g\n', K);
  printf('esquinas = %s rad/s\n', lista([polo_doble, cero]));
  printf('pendientes de la asíntota = %s dB/década\n', lista([-20, -20 - 40, -20 - 40 + 20]));
  printf('fase en ω → 0 y en ω → ∞ = %s °\n', lista([-90, -90 + 90 - 180]));
end

function texto = lista(x)
  % Los valores separados por comas, con 6 cifras.
  texto = strjoin(arrayfun(@(v) sprintf('%.6g', v), x, 'UniformOutput', false), ', ');
end

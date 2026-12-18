function ejemplo_2_3()
  % Ejemplo 2.3 (Alexander y Sadiku, 3.ª ed., sección 2.2, p. 35): ley de Ohm instante a instante.
  % v = 20 sen(pi t) V sobre 5 kΩ: i = 4 sen(pi t) mA y p = 80 sen^2(pi t) mW, en un período de 2 s.
  % Respuesta del libro: pico de i de 4 mA; p entre 0 y 80 mW, con promedio de 40 mW.
  R = 5e3;                       % Ω
  t = linspace(0, 2, 200001);    % un período, con pasos de 10 µs
  v = 20 * sin(pi * t);
  i = v / R;
  p = v .* i;
  p_media = trapz(t, p) / 2;     % integral sobre el período dividida por el período
  printf('i pico = %.6g mA\n', max(i) * 1e3);
  printf('p máx = %.6g mW\n', max(p) * 1e3);
  printf('p media = %.6g mW\n', p_media * 1e3);
end

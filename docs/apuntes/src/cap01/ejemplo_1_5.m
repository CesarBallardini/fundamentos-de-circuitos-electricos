function ejemplo_1_5()
  % Ejemplo 1.5 (Alexander y Sadiku, 3.ª ed., sección 1.5, pp. 12–13): la misma corriente con dos leyes.
  % p = v i en t = 3 ms, con i = 5 cos 60πt A y a) v = 3i, b) v = 3 di/dt.
  % Respuesta del libro: a) p = 53.48 W (75 cos^2 0.18π da 53.47 W); b) p = -6.396 kW.
  t = 3e-3;                            % s
  i = 5 * cos(60*pi*t);                % A
  di_dt = -300*pi * sin(60*pi*t);      % A/s
  p_a = (3 * i) * i;                   % a) v = 3i
  p_b = (3 * di_dt) * i;               % b) v = 3 di/dt
  printf('a) p = %.6g W\n', p_a);
  printf('b) p = %.6g kW\n', p_b / 1e3);
end

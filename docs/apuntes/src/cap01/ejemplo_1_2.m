function ejemplo_1_2()
  % Ejemplo 1.2 (Alexander y Sadiku, 3.ª ed., sección 1.3, p. 8): de la carga a la corriente.
  % i = dq/dt con q = 5t sen 4πt mC (regla del producto), en t = 0.5 s.
  % Respuesta del libro: i = 10π = 31.42 mA.
  t = 0.5;   % s
  i = 5 * sin(4*pi*t) + 20*pi*t * cos(4*pi*t);   % mA: dq/dt de q = 5t sen 4πt mC
  printf('i(0.5 s) = %.6g mA\n', i);
end

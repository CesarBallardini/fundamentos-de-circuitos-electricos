function ejemplo_1_8()
  % Ejemplo 1.8 (Alexander y Sadiku, 3.ª ed., sección 1.7, p. 18): la tensión que acelera el haz de un tubo de imagen.
  % i = e dn/dt y Vo = p/|i|.
  % Respuesta del libro: i = -1.6e-4 A, Vo = 25 000 V.
  e = -1.6e-19;   % carga del electrón, C (redondeada como en el libro)
  dn_dt = 1e15;   % electrones por segundo
  p = 4;          % W
  i = e * dn_dt;  % A
  printf('i = %.6g mA\n', i * 1e3);
  printf('Vo = %.6g kV\n', p / abs(i) / 1e3);
end

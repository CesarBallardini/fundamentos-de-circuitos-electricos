function propio_1_2()
  % Ejemplo propio 1.2 (apuntes del capítulo 1, sección 1.5): una potencia que cambia de signo.
  % p = v i con v = 5 cos(πt) V e i = 2 sen(πt) A; energía = integral de p (con integral, en forma numérica).
  % Resultado de los apuntes: p(0.125 s) = 3.5355 W, p(0.75 s) = -5 W, w(0 a 0.5 s) = 1.5915 J, w(0 a 1 s) = 0.
  potencia = @(t) 5 * cos(pi * t) .* 2 .* sin(pi * t);   % W: v·i
  w_periodo = round(integral(potencia, 0, 1) * 1e9) / 1e9 + 0;   % sin el ruido de redondeo (ni -0)
  printf('p(0.125 s) = %.6g W\n', potencia(0.125));
  printf('p(0.75 s) = %.6g W\n', potencia(0.75));
  printf('w(0 a 0.5 s) = %.6g J\n', integral(potencia, 0, 0.5));
  printf('w(0 a 1 s) = %.6g J\n', w_periodo);
end

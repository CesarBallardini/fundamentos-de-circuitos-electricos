function problema_1_15()
  % Problema 1.15 (Alexander y Sadiku, 3.ª ed., secciones 1.4 y 1.5): carga, potencia y energía con v = 5 di/dt.
  % v = L di/dt, p = v i; q y W integrando exponenciales en forma cerrada.
  A = 3; a = 2; L = 5;                          % A, 1/s, H
  coef_p = -L * a * A^2;                        % W: p = coef_p e^(-2at)
  q = A / a * (1 - exp(-a*2));                  % C, integral de A e^-at entre 0 y 2 s
  W = coef_p / (2*a) * (1 - exp(-2*a*3));       % J, integral de p entre 0 y 3 s
  p_t = sprintf('$%ge^{-%gt}$', coef_p, 2*a);
  printf('a) q = %.6g C\n', q);
  printf('b) p(t) = %s W\n', p_t);
  printf('c) W = %.6g J\n', W);
end

function problema_de_practica_6_12()
  % Problema de práctica 6.12 (Alexander y Sadiku, 3.ª ed., sección 6.5, p. 233): inductores con corrientes iniciales.
  % Figura 6.34: i1 = 0.6 exp(-2t) A en 6 H, i(0) = 1.4 A; 3 H en paralelo y 8 H en serie.
  % Respuesta del libro: a) 0.8 A; b) -0.4 + 1.2e^(-2t), -0.4 + 1.8e^(-2t) A; c) -36, -7.2, -28.8 e^(-2t) V (permutadas).
  I1 = 0.6; a = 2;                  % i1 = I1 exp(-a t)
  i2_0 = 1.4 - I1;                  % A, LCK en t = 0
  V1 = -6 * a * I1;                 % v1 = 6 di1/dt = V1 exp(-a t)
  i2_k = i2_0 + V1 / (3 * a);       % i2 = i2(0) + (1/3) integral de v1
  i2_e = -V1 / (3 * a);
  i_k = i2_k; i_e = i2_e + I1;      % i = i1 + i2
  V2 = -8 * a * i_e;                % v2 = 8 di/dt
  e = @(t) exp(-a * t);
  printf('a) i2(0) = %.6g A\n', i2_0);
  printf('b) i2(t) = %s A\n', sprintf('$%g+%ge^{-2t}$', i2_k, i2_e));
  printf('b) i(t) = %s A\n', sprintf('$%g+%ge^{-2t}$', i_k, i_e));
  printf('c) v1(t) = %s V\n', sprintf('$%ge^{-2t}$', V1));
  printf('c) v2(t) = %s V\n', sprintf('$%ge^{-2t}$', V2));
  printf('c) v(t) = %s V\n', sprintf('$%ge^{-2t}$', V1 + V2));
  printf('i1(0.5 s) = %.6g A\n', I1 * e(0.5));
  printf('i2(0.5 s) = %.6g A\n', i2_k + i2_e * e(0.5));
  printf('v(0.5 s) = %.6g V\n', (V1 + V2) * e(0.5));
end

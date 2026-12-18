function problema_7_8()
  % Problema 7.8 (Alexander y Sadiku, 3.ª ed., sección 7.2): R, C y energía a partir de la respuesta natural.
  R = 10 / 0.2;
  tau = 0.25;
  C = tau / R;
  printf('a) R = %.6g Ω\n', R);
  printf('a) C = %.6g mF\n', C * 1e3);
  printf('b) τ = %.6g s\n', tau);
  printf('c) w(0) = %.6g J\n', 0.5 * C * 10^2);
  printf('d) t 50 %% = %.6g ms\n', tau * log(2) / 2 * 1e3);
end

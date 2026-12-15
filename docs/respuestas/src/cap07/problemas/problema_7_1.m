function problema_7_1()
  % Problema 7.1 (Alexander y Sadiku, 3.ª ed., sección 7.2): R y C a partir de la respuesta natural.
  R = 56 / 8e-3;
  tau = 1 / 200;
  C = tau / R;
  printf('a) R = %.6g kΩ\n', R / 1e3);
  printf('a) C = %.6g µF\n', C * 1e6);
  printf('b) τ = %.6g ms\n', tau * 1e3);
  printf('c) t mitad = %.6g ms\n', tau * log(2) * 1e3);
end

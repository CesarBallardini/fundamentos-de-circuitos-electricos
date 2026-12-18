function problema_9_77()
  % Problema 9.77 (Alexander y Sadiku, 3.ª ed., sección 9.8): un desfasador RC.
  % Vo/Vi = 1/(1 + j omega R C); 45° cuando omega R C = 1.
  R = 5; C = 20e-9;
  omega = 2 * pi * 2e6;
  H = 1 / (1 + 1j * omega * R * C);
  printf('a) desfase = %.6g °\n', angle(H) * 180 / pi);
  printf('b) f = %.6g MHz\n', 1 / (2 * pi * R * C) / 1e6);
end

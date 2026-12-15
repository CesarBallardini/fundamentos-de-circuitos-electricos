function problema_14_42()
  % Problema 14.42 (Alexander y Sadiku, 3.ª ed., sección 14.6): ω0, Q y B de un RLC en serie y de uno en paralelo.
  % a) RLC en serie con R = 2 + 6 Ω, L = 1 H, C = 0.4 F; b) en paralelo con R = 2 kΩ, L = 20 mH, C = 3 µF ∥ 6 µF.
  Ra = 2 + 6;   % a) en serie
  La = 1;
  Ca = 0.4;
  w0a = 1 / sqrt(La * Ca);
  Rb = 2e3;   % b) en paralelo
  Lb = 20e-3;
  Cb = 3e-6 * 6e-6 / (3e-6 + 6e-6);
  w0b = 1 / sqrt(Lb * Cb);
  printf('a) ω0 = %.6g rad/s\n', w0a);
  printf('a) Q = %.6g\n', w0a * La / Ra);
  printf('a) B = %.6g rad/s\n', Ra / La);
  printf('b) ω0 = %.6g rad/s\n', w0b);
  printf('b) Q = %.6g\n', w0b * Rb * Cb);
  printf('b) B = %.6g rad/s\n', 1 / (Rb * Cb));
end

function problema_10_90()
  % Problema 10.90 (Alexander y Sadiku, 3.ª ed., sección 10.9): el puente de Wien.
  % Expresiones como texto; VL/Vi en f0 con R = 1 kΩ y C = 1 µF.
  R = 1e3; C = 1e-6;
  w0 = 1 / (R*C);                             % w0 RC = 1
  Zs = R + 1/(1i*w0*C);
  Zp = 1 / (1/R + 1i*w0*C);
  VL = real(Zp / (Zs + Zp));                  % en f0 la parte imaginaria se anula
  printf('VL/Vi = %s\n', '$\dfrac{1}{3+j(\omega RC-1/\omega RC)}$');
  printf('f0 = %s\n', '$\dfrac{1}{2\pi RC}$');
  printf('VL/Vi en f0 = %.6g\n', VL);
  printf('Av = %.6g\n', 1 / VL);
end

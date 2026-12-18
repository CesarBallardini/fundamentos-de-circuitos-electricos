function problema_19_60()
  % Problema 19.60 (Alexander y Sadiku, 3.ª ed., sección 19.6): una T que realiza una matriz z a 10⁶ rad/s.
  w = 1e6;
  z = [4+3j, 2; 2, 5-1j] * 1e3;
  Z1 = z(1, 1) - z(1, 2); Z3 = z(1, 2); Z2 = z(2, 2) - z(1, 2);
  printf('rama de entrada = %s\n', sprintf('%.4g kΩ en serie con %.4g mH', real(Z1) / 1e3, imag(Z1) / w * 1e3));
  printf('rama común = %s\n', sprintf('%.4g kΩ', real(Z3) / 1e3));
  printf('rama de salida = %s\n', sprintf('%.4g kΩ en serie con %.4g nF', real(Z2) / 1e3, -1 / (w * imag(Z2)) * 1e9));
end

function problema_9_81()
  % Problema 9.81 (Alexander y Sadiku, 3.ª ed., sección 9.8): un puente de ca general.
  % Equilibrio Zx = Z3 Z2/Z1: una resistencia en serie con un capacitor, Cx = -1/(omega Im Zx).
  R1 = 400; R2 = 600; R3 = 1.2e3; C2 = 0.3e-6;
  omega = 1e3;   % cualquier frecuencia da el mismo resultado
  Zx = R3 * (R2 + 1 / (1j * omega * C2)) / R1;
  printf('Rx = %.6g kΩ\n', real(Zx) / 1e3);
  printf('Cx = %.6g µF\n', -1 / (omega * imag(Zx)) * 1e6);
end

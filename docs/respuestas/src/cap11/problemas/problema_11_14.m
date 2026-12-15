function problema_11_14()
  % Problema 11.14 (Alexander y Sadiku, 3.ª ed., sección 11.3): carga para la máxima transferencia de potencia.
  % VTh = Is·(jωL || 12); ZTh = 8 + 1/(jωC) + (jωL || 12); ZL = ZTh*, Pmáx = |VTh|²/(8RTh).
  Is = 5; omega = 40;          % A (pico), rad/s
  ZL = 1i * omega * 7.5e-3;    % Ω
  Zp = ZL * 12 / (ZL + 12);    % 7.5 mH || 12 Ω
  VTh = Is * Zp;
  ZTh = 8 + 1 / (1i * omega * 40e-3) + Zp;
  printf('ZTh = %.6g%+.6gj Ω\n', real(ZTh), imag(ZTh));
  printf('ZL = %.6g%+.6gj Ω\n', real(conj(ZTh)), imag(conj(ZTh)));
  printf('Pmáx = %.6g W\n', abs(VTh)^2 / (8 * real(ZTh)));
end

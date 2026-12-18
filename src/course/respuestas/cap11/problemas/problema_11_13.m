function problema_11_13()
  % Problema 11.13 (Alexander y Sadiku, 3.ª ed., sección 11.3): carga adaptada a un equivalente de Thevenin dado.
  % ZL = ZTh*; Pmáx = |VTh|²/(8RTh) con VTh de pico.
  ZTh = 120 + 60i; VTh = 110;   % Ω, V (pico)
  printf('ZL = %.6g%+.6gj Ω\n', real(conj(ZTh)), imag(conj(ZTh)));
  printf('Pmáx = %.6g W\n', VTh^2 / (8 * real(ZTh)));
end

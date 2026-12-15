function problema_11_12()
  % Problema 11.12 (Alexander y Sadiku, 3.ª ed., sección 11.3): carga para la máxima transferencia de potencia.
  % Nodal en b y c: con la fuente, Vb = VTh; con la fuente en cortocircuito y 1 A en b, Vb = ZTh.
  % ZL = ZTh*, Pmáx = |VTh|²/(8RTh).
  Vs = 40;                        % V, pico
  ZL = 2i; ZC = 1 / (1i / 3);     % Ω: j2 y -j3
  Y = [1 / 4 + 1 / ZC, -1 / ZC;
       -1 / ZC,        1 / ZL + 1 / ZC + 1 / 5];
  v = Y \ [Vs / 4; Vs / ZL];
  VTh = v(1);
  v = Y \ [1; 0];
  ZTh = v(1);
  printf('ZTh = %.6g%+.6gj Ω\n', real(ZTh), imag(ZTh));
  printf('ZL = %.6g%+.6gj Ω\n', real(conj(ZTh)), imag(conj(ZTh)));
  printf('Pmáx = %.6g W\n', abs(VTh)^2 / (8 * real(ZTh)));
end

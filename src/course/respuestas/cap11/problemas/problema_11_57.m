function problema_11_57()
  % Problema 11.57 (Alexander y Sadiku, 3.ª ed., sección 11.7): potencia que entrega una fuente controlada.
  % Nodal en b, c y d con 2Vo entrando a d; S = Vd (2Vo)* (eficaz) o la mitad (pico).
  ZC = 1 / 1i; ZL = 2i;   % Ω: -j1 y j2
  Y = [1 / 4 + 1 + 1 / ZC, -1 / ZC,                  0;
       -1 / ZC,             1 / ZC + 1 / ZL + 1 / 2, -1 / 2;
       -2,                 -1 / 2,                    1 / 2];
  v = Y \ [24 / 4; 0; 0];
  S = v(3) * conj(2 * v(1));   % fasor eficaz
  pico = 0.5 * S;              % fasor de pico
  printf('P entregada = %.6g W\n', real(S));
  printf('Q entregada = %.6g VAR\n', imag(S));
  printf('S entregada = %.6g%+.6gj VA\n', real(S), imag(S));
  printf('con fasor de pico: P entregada = %.6g W\n', real(pico));
  printf('con fasor de pico: Q entregada = %.6g VAR\n', imag(pico));
  printf('con fasor de pico: S entregada = %.6g%+.6gj VA\n', real(pico), imag(pico));
end

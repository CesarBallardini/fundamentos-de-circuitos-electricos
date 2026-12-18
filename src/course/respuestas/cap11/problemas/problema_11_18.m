function problema_11_18()
  % Problema 11.18 (Alexander y Sadiku, 3.ª ed., sección 11.3): red de dos fuentes con la carga entre r y tierra.
  % Supernodo c–t (Vt = Vc − Vs) y nodal en c, m y r; Vr con las fuentes es VTh, Vr con 1 A y las fuentes
  % pasivadas es ZTh; ZL = ZTh*, Pmáx = |VTh|²/(8RTh).
  v = nodal(60, 5, 0);
  VTh = v(3);
  v = nodal(0, 0, 1);
  ZTh = v(3);
  printf('ZTh = %.6g%+.6gj Ω\n', real(ZTh), imag(ZTh));
  printf('ZL = %.6g%+.6gj Ω\n', real(conj(ZTh)), imag(conj(ZTh)));
  printf('Pmáx = %.6g W\n', abs(VTh)^2 / (8 * real(ZTh)));
end

function v = nodal(Vs, Is, I_prueba)
  % Tensiones [Vc; Vm; Vr] con Vt = Vc - Vs (supernodo c-t).
  ZC = 1 / (1i * 0.1); ZL = 20i;   % Ω: -j10 y j20
  Y = [1 / 40 + 1 / ZC + 1 / 40 + 1 / 80, -2 / 40,          -1 / ZC - 1 / 80;
       -2 / 40,                             2 / 40 + 1 / ZL,  0;
       -1 / 80 - 1 / ZC,                    0,                1 / 80 + 1 / ZC];
  b = [Is + Vs * (1 / 40 + 1 / ZC); -Vs / 40; I_prueba - Vs / ZC];
  v = Y \ b;
end

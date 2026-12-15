function problema_11_55()
  % Problema 11.55 (Alexander y Sadiku, 3.ª ed., sección 11.7): potencia compleja de cada elemento.
  % Nodal en b; S = V I* de cada elemento (convención pasiva).
  Va = 40; Vc = 50i;                    % V rms, las dos fuentes
  ZC = complex(0, -20); ZL = 10i;       % Ω
  Vb = (Va / ZC + Vc / ZL) / (1 / ZC + 1 / 20 + 1 / ZL);   % nodal en b
  I_c = (Va - Vb) / ZC;                 % de a hacia b
  I_l = (Vb - Vc) / ZL;                 % de b hacia c
  printf('S 40 V = %.6g%+.6gj VA\n', real(-Va * conj(I_c)), imag(-Va * conj(I_c)));
  printf('S −j20 Ω = %.6g%+.6gj VA\n', real(abs(I_c)^2 * ZC), imag(abs(I_c)^2 * ZC));
  printf('S 20 Ω = %.6g%+.6gj VA\n', real(complex(abs(Vb)^2 / 20)), imag(complex(abs(Vb)^2 / 20)));
  printf('S j10 Ω = %.6g%+.6gj VA\n', real(abs(I_l)^2 * ZL), imag(abs(I_l)^2 * ZL));
  printf('S 50 V = %.6g%+.6gj VA\n', real(Vc * conj(I_l)), imag(Vc * conj(I_l)));
end

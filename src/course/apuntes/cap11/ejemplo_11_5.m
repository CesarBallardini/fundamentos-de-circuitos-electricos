function ejemplo_11_5()
  % Ejemplo 11.5 (Alexander y Sadiku, 3.ª ed., sección 11.3, p. 466): la carga que extrae la máxima potencia.
  % ZTh = j5 + 4 ∥ (8 − j6); VTh por divisor; ZL = ZTh*, Pmáx = |VTh|²/(8RTh).
  % Respuesta del libro: ZL = 2.933 − j4.467 Ω, Pmáx = 2.368 W (ZTh = 2.933 + j4.467 Ω, VTh = 7.454∠−10.3° V).
  Vs = 10;                         % V, pico
  Zr = 8 - 6i;                     % Ω, la rama que baja
  ZTh = 5i + 4 * Zr / (4 + Zr);    % j5 en serie con 4 || (8 - j6)
  VTh = Vs * Zr / (4 + Zr);        % divisor de tensión
  printf('ZTh = %.6g%+.6gj Ω\n', real(ZTh), imag(ZTh));
  printf('VTh = %.6g%+.6gj V\n', real(VTh), imag(VTh));
  printf('ZL = %.6g%+.6gj Ω\n', real(conj(ZTh)), imag(conj(ZTh)));
  printf('Pmáx = %.6g W\n', abs(VTh)^2 / (8 * real(ZTh)));
end

function problema_de_practica_14_7()
  % Problema de práctica 14.7 (Alexander y Sadiku, 3.ª ed., sección 14.5, p. 634): diseño de un RLC en serie con Q = 50.
  % ω0 = QR/L, C = 1/(ω0²L), B = R/L, ω1,2 = ∓R/2L + √((R/2L)² + ω0²); P = Vm²/2R en ω0 y la mitad en ω1, ω2.
  % Respuesta del libro: 0.625 µF; 7920, 8080 y 160 rad/s; 1.25, 0.625 y 0.625 kW.
  R = 4; L = 25e-3; Q = 50; Vm = 100;
  omega0 = Q * R / L;
  C = 1 / (omega0^2 * L);
  raiz = sqrt((R / (2 * L))^2 + omega0^2);
  printf('C = %.6g µF\n', C * 1e6);
  printf('ω1 = %.6g rad/s\n', raiz - R / (2 * L));
  printf('ω2 = %.6g rad/s\n', raiz + R / (2 * L));
  printf('B = %.6g rad/s\n', R / L);
  printf('P en ω0 = %.6g kW\n', Vm^2 / (2 * R) / 1e3);
  printf('P en ω1 y ω2 = %.6g kW\n', Vm^2 / (4 * R) / 1e3);
end

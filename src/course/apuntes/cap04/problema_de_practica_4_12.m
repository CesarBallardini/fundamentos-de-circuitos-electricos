function problema_de_practica_4_12()
  % Problema de práctica 4.12 (Alexander y Sadiku, 3.ª ed., sección 4.6, p. 148): Norton con una fuente controlada.
  % vn = 3va; LCK en el supernodo {n, a} con una corriente de prueba ip en a (figura 4.45).
  % Respuesta del libro: RN = 1 Ω, IN = 10 A.
  G = [1/6, 1/2;    % supernodo {n, a}: vn/6 + va/2 = 10 + ip
       1,  -3];     % fuente controlada: vn − va = 2va
  x0 = G \ [10; 0];
  x1 = G \ [11; 0];
  vn_cc = 3 * 0;    % con a en corto, va = 0 y vn = 0
  printf('VTh = %.6g V\n', x0(2));
  printf('IN = %.6g A\n', 10 - vn_cc / 6);
  printf('RN = %.6g Ω\n', x1(2) - x0(2));
end

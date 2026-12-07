function varargout = practica_10_2()
  % Problema de practica 10.2 (Alexander y Sadiku, 3.a ed., seccion 10.2): supernodo en ca (figura 10.6).
  % Planteo MNA: incognitas [Vs; V1; V2; I15; I20].
  % Respuesta del libro: V1 = 19.36 /69.67 grados V, V2 = 3.376 /165.7 grados V.
  y4 = 1/4; yL = 1/(4j); yC = 1/(-1j); y2 = 1/2;
  E = 20*exp(1j*60*pi/180);
  A = [ y4, -y4,       0,       1,  0;    % nodo s
       -y4,  y4 + yL,  0,       0,  1;    % nodo 1
        0,   0,        yC + y2, 0, -1;    % nodo 2
        1,   0,        0,       0,  0;    % Vs = 15
        0,   1,       -1,       0,  0];   % V1 - V2 = E
  b = [0; 0; 0; 15; E];
  x = A \ b;
  Vs = x(1); V1 = x(2); V2 = x(3); I15 = x(4); I20 = x(5);
  S = [(Vs - V1)*conj(y4*(Vs - V1)), V1*conj(yL*V1), V2*conj(yC*V2), V2*conj(y2*V2), ...
       Vs*conj(I15), (V1 - V2)*conj(I20)] / 2;
  r = struct('A', A, 'b', b, 'V1', V1, 'V2', V2, 'S', S, 'sumaS', sum(S));
  if nargout > 0
    varargout{1} = r;
  else
    printf('V1 = %.4f /%.2f grados V\nV2 = %.4f /%.2f grados V\n', abs(V1), angle(V1)*180/pi, abs(V2), angle(V2)*180/pi);
    printf('Suma de potencias complejas absorbidas: %.2e VA\n', abs(r.sumaS));
  end
end

%!test
%! r = practica_10_2();
%! assert(abs(r.V1), 19.36, 5e-3);
%! assert(angle(r.V1)*180/pi, 69.67, 0.01);
%! assert(abs(r.V2), 3.376, 5e-3);
%! assert(angle(r.V2)*180/pi, 165.7, 0.05);
%! assert(abs(r.sumaS), 0, 1e-9);

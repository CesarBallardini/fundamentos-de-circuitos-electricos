function varargout = ejemplo_10_2()
  % Ejemplo 10.2 (Alexander y Sadiku, 3.a ed., seccion 10.2): supernodo en ca (figura 10.4).
  % Planteo MNA: incognitas [V1; V2; IV]; la fuente de 10/45 grados V va de 1 (+) a 2 (-).
  % Respuesta del libro: V1 = 25.78 /-70.48 grados V, V2 = 31.41 /-87.18 grados V.
  yC = 1/(-3j); y4 = 1/4; yL = 1/(6j); y12 = 1/12;
  E = 10*exp(1j*45*pi/180);
  A = [ yC + y4, -y4,             1;    % nodo 1 (entran 3 A)
       -y4,       y4 + yL + y12, -1;    % nodo 2
        1,       -1,              0];   % fuente: V1 - V2 = E
  b = [3; 0; E];
  x = A \ b;
  V1 = x(1); V2 = x(2); IV = x(3);
  S = [V1*conj(yC*V1), (V1 - V2)*conj(y4*(V1 - V2)), V2*conj(yL*V2), V2*conj(y12*V2), ...
       (0 - V1)*conj(3), (V1 - V2)*conj(IV)] / 2;
  r = struct('A', A, 'b', b, 'V1', V1, 'V2', V2, 'S', S, 'sumaS', sum(S));
  if nargout > 0
    varargout{1} = r;
  else
    printf('V1 = %.4f /%.2f grados V\nV2 = %.4f /%.2f grados V\n', abs(V1), angle(V1)*180/pi, abs(V2), angle(V2)*180/pi);
    printf('Suma de potencias complejas absorbidas: %.2e VA\n', abs(r.sumaS));
  end
end

%!test
%! r = ejemplo_10_2();
%! assert(abs(r.V1), 25.78, 5e-3);
%! assert(angle(r.V1)*180/pi, -70.48, 0.01);
%! assert(abs(r.V2), 31.41, 5e-3);
%! assert(angle(r.V2)*180/pi, -87.18, 0.01);
%! assert(abs(r.sumaS), 0, 1e-9);

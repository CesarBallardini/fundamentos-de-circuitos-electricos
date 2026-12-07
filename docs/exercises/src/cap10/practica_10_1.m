function varargout = practica_10_1()
  % Problema de practica 10.1 (Alexander y Sadiku, 3.a ed., seccion 10.2): analisis nodal en ca (figura 10.3),
  % w = 2 rad/s. 10 sen 2t A = 10 cos(2t - 90 grados): fasor -10j. Incognitas [V1; V2; V3; IE], vx = V1.
  % Respuesta del libro: v1 = 11.32 sen(2t + 60.01 grados) V, v2 = 33.02 sen(2t + 57.12 grados) V.
  w = 2;
  Is = 10*exp(-1j*pi/2);
  y2 = 1/2; yC = 1j*w*0.2; yL = 1/(1j*w*2); y4 = 1/4;
  A = [ y2 + yC, -yC,            0,   0;    % nodo 1 (entra Is)
       -yC,       yC + yL + y4, -y4,  0;    % nodo 2
        0,       -y4,            y4,  1;    % nodo 3
       -3,        0,             1,   0];   % fuente dependiente: V3 = 3 V1
  b = [Is; 0; 0; 0];
  x = A \ b;
  V1 = x(1); V2 = x(2); V3 = x(3); IE = x(4);
  S = [V1*conj(y2*V1), (V1 - V2)*conj(yC*(V1 - V2)), V2*conj(yL*V2), (V2 - V3)*conj(y4*(V2 - V3)), ...
       (0 - V1)*conj(Is), V3*conj(IE)] / 2;
  r = struct('A', A, 'b', b, 'V1', V1, 'V2', V2, 'S', S, 'sumaS', sum(S));
  if nargout > 0
    varargout{1} = r;
  else
    printf('v1(t) = %.3f sen(2t + %.2f grados) V\n', abs(V1), angle(V1)*180/pi + 90);
    printf('v2(t) = %.3f sen(2t + %.2f grados) V\n', abs(V2), angle(V2)*180/pi + 90);
    printf('Suma de potencias complejas absorbidas: %.2e VA\n', abs(r.sumaS));
  end
end

%!test
%! r = practica_10_1();
%! assert(abs(r.V1), 11.32, 1e-2);
%! assert(angle(r.V1)*180/pi + 90, 60.01, 0.05);
%! assert(abs(r.V2), 33.02, 1e-2);
%! assert(angle(r.V2)*180/pi + 90, 57.12, 0.05);
%! assert(abs(r.sumaS), 0, 1e-9);

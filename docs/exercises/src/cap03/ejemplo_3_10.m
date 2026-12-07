function varargout = ejemplo_3_10()
  % Ejemplo 3.10 (Alexander y Sadiku, 3.a ed., seccion 3.8): tensiones de nodo (figura 3.31).
  % Planteo MNA: incognitas [v1; v2; v3; iV], iV = i(v1) de SPICE.
  % Respuesta del libro: V1 = 120 V, V2 = 81.29 V, V3 = 89.032 V.
  A = [ 1/20, -1/20,              0,           1;    % nodo 1
       -1/20,  1/20 + 1/30 + 1/10, -1/10,      0;    % nodo 2
        0,    -1/10,              1/10 + 1/40, 0;    % nodo 3 (entran 3 A)
        1,     0,                 0,           0];   % fuente: v1 = 120
  b = [0; 0; 3; 120];
  x = A \ b;
  v1 = x(1); v2 = x(2); v3 = x(3); iV = x(4);
  P = [(v1 - v2)^2/20, v2^2/30, (v2 - v3)^2/10, v3^2/40, v1*iV, (0 - v3)*3];
  r = struct('A', A, 'b', b, 'v1', v1, 'v2', v2, 'v3', v3, 'iV', iV, 'P', P, 'sumaP', sum(P));
  if nargout > 0
    varargout{1} = r;
  else
    printf('V1 = %.4f V\nV2 = %.4f V\nV3 = %.4f V\n', v1, v2, v3);
    printf('Suma de potencias absorbidas: %.2e W\n', r.sumaP);
  end
end

%!test
%! r = ejemplo_3_10();
%! assert(r.v1, 120, 1e-9);
%! assert(r.v2, 81.29, 5e-3);
%! assert(r.v3, 89.032, 5e-4);
%! assert(r.sumaP, 0, 1e-9);

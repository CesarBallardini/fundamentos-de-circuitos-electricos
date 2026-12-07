function varargout = ejemplo_3_3()
  % Ejemplo 3.3 (Alexander y Sadiku, 3.a ed., seccion 3.3): analisis nodal con un supernodo (figura 3.9).
  % Planteo MNA: incognitas [v1; v2; iV], con iV la corriente por la fuente de 2 V de + a -, por dentro.
  % Respuesta del libro: v1 = -7.333 V, v2 = -5.333 V.
  A = [ 1/2 + 1/10, -1/10,       -1;    % nodo 1: v1/2 + (v1 - v2)/10 - iV = 2
       -1/10,        1/4 + 1/10,  1;    % nodo 2: v2/4 + (v2 - v1)/10 + iV = -7
       -1,           1,           0];   % fuente: v2 - v1 = 2
  b = [2; -7; 2];
  x = A \ b;
  v1 = x(1); v2 = x(2); iV = x(3);
  % Potencia absorbida por cada elemento (convencion pasiva).
  P = [v1^2/2, (v1 - v2)^2/10, v2^2/4, (0 - v1)*2, (v2 - 0)*7, (v2 - v1)*iV];
  r = struct('A', A, 'b', b, 'v1', v1, 'v2', v2, 'iV', iV, 'P', P, 'sumaP', sum(P));
  if nargout > 0
    varargout{1} = r;
  else
    printf('v1 = %.4f V\nv2 = %.4f V\niV = %.4f A\n', v1, v2, iV);
    printf('Suma de potencias absorbidas: %.2e W\n', r.sumaP);
  end
end

%!test
%! r = ejemplo_3_3();
%! assert(r.v1, -22/3, 1e-12);
%! assert(r.v2, -16/3, 1e-12);
%! assert(r.sumaP, 0, 1e-9);
